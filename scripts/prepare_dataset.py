"""Prepara o dataset de fine-tuning do CenaSegura (Sprint 2).

Dataset: Construction Site Safety (Roboflow Universe, licença CC BY 4.0)
https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety
Versão 30 (raw images): 717 imagens e 25 classes — EPIs, violações
(NO-Hardhat, NO-Mask, NO-Safety Vest), pessoas, cones, máquinas e
veículos de canteiro de obras. Acima do mínimo de 10 classes do
enunciado. (O dataset Mining Safety foi descartado: a descrição
prometia 13 classes, mas os dados reais tinham só 6.)

Como baixar (uma vez, na Sprint 1/2):
1. Crie uma conta gratuita em roboflow.com.
2. Abra a página do dataset acima e clique em "Download this Dataset".
3. Escolha o formato "YOLOv8" e baixe o zip para a pasta downloads/
   deste projeto (ou passe o caminho do zip como argumento).

Uso:
    python scripts/prepare_dataset.py [caminho/do/dataset.zip]

O script extrai o zip, remove a classe Undefined remapeando os
rótulos, conta instâncias por classe, gera dataset/ + data.yaml e
salva o relatório em docs/dataset-report.json.
"""

from __future__ import annotations

import json
import shutil
import sys
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOWNLOADS = ROOT / "downloads"
DATASET = ROOT / "dataset"
DROP_CLASSES = {"undefined"}  # comparação sem diferenciar maiúsculas


def remap_label_lines(lines: list[str], old_to_new: dict[int, int]) -> list[str]:
    """Reescreve linhas YOLO descartando classes fora do mapa."""
    out = []
    for line in lines:
        parts = line.split()
        if not parts:
            continue
        old_id = int(parts[0])
        if old_id not in old_to_new:
            continue
        out.append(" ".join([str(old_to_new[old_id])] + parts[1:]))
    return out


def read_names(data_yaml: Path) -> list[str]:
    """Lê a lista `names` de um data.yaml do Roboflow (formato lista)."""
    text = data_yaml.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.strip().startswith("names:"):
            raw = line.split(":", 1)[1].strip()
            if raw.startswith("["):
                return [n.strip().strip("'\"") for n in raw.strip("[]").split(",") if n.strip()]
    # formato em bloco:
    names, in_names = [], False
    for line in text.splitlines():
        if line.strip() == "names:":
            in_names = True
            continue
        if in_names:
            stripped = line.strip()
            if stripped.startswith("- "):
                names.append(stripped[2:].strip().strip("'\""))
            elif ":" in stripped and stripped.split(":")[0].strip().isdigit():
                names.append(stripped.split(":", 1)[1].strip().strip("'\""))
            elif stripped and not line.startswith(" "):
                break
    return names


def main() -> None:
    if len(sys.argv) > 1:
        zip_path = Path(sys.argv[1])
    else:
        candidates = sorted(DOWNLOADS.glob("*.zip"))
        if not candidates:
            print("Nenhum zip em downloads/. Baixe o dataset no Roboflow (formato YOLOv8) e tente de novo.")
            raise SystemExit(1)
        if len(candidates) > 1:
            print("Há mais de um zip em downloads/. Apague os antigos ou informe o zip certo:")
            for candidate in candidates:
                print(f"  python scripts/prepare_dataset.py downloads/{candidate.name}")
            raise SystemExit(1)
        zip_path = candidates[0]

    extract_dir = DOWNLOADS / "roboflow_export"
    if extract_dir.exists():
        shutil.rmtree(extract_dir)
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(extract_dir)

    source_yaml = next(extract_dir.rglob("data.yaml"))
    source_root = source_yaml.parent
    old_names = read_names(source_yaml)
    keep = [n for n in old_names if n.lower() not in DROP_CLASSES]
    old_to_new = {old_names.index(n): i for i, n in enumerate(keep)}
    print(f"Classes originais: {len(old_names)} | mantidas: {len(keep)} -> {keep}")

    if DATASET.exists():
        shutil.rmtree(DATASET)
    counts: Counter[str] = Counter()
    split_images: dict[str, int] = {}
    for split in ("train", "valid", "test"):
        src_images = source_root / split / "images"
        src_labels = source_root / split / "labels"
        if not src_images.exists():
            continue
        out_split = "val" if split == "valid" else split
        img_out = DATASET / out_split / "images"
        lbl_out = DATASET / out_split / "labels"
        img_out.mkdir(parents=True)
        lbl_out.mkdir(parents=True)
        total = 0
        for img in sorted(src_images.iterdir()):
            if img.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
                continue
            label_file = src_labels / f"{img.stem}.txt"
            lines = label_file.read_text(encoding="utf-8").splitlines() if label_file.exists() else []
            new_lines = remap_label_lines(lines, old_to_new)
            for line in new_lines:
                counts[keep[int(line.split()[0])]] += 1
            shutil.copy(img, img_out / img.name)
            (lbl_out / f"{img.stem}.txt").write_text(
                "\n".join(new_lines) + ("\n" if new_lines else ""), encoding="utf-8"
            )
            total += 1
        split_images[out_split] = total

    names_yaml = "\n".join(f"  {i}: {name}" for i, name in enumerate(keep))
    test_line = "\ntest: test/images" if "test" in split_images else ""
    (ROOT / "data.yaml").write_text(
        f"path: dataset\ntrain: train/images\nval: val/images{test_line}\n\nnames:\n{names_yaml}\n",
        encoding="utf-8",
    )
    report = {
        "dataset": f"Construction Site Safety (Roboflow Universe, CC BY 4.0) — {zip_path.name}",
        "url": "https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety",
        "classes_mantidas": keep,
        "classes_descartadas": [n for n in old_names if n.lower() in DROP_CLASSES],
        "imagens_por_split": split_images,
        "instancias_por_classe": dict(counts),
    }
    (ROOT / "docs" / "dataset-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Imagens por split: {split_images}")
    print(f"Instâncias por classe: {dict(counts)}")
    print("data.yaml e docs/dataset-report.json gerados. Próximo passo: python scripts/train.py")


if __name__ == "__main__":
    main()
