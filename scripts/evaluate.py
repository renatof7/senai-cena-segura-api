"""Avaliação formal do modelo (evidência do critério 6).

Roda o YOLO11n pré-treinado sobre o COCO128 (128 imagens rotuladas do
COCO, baixado automaticamente pelo Ultralytics) e produz:
- mAP50 e mAP50-95 gerais;
- AP50 das 12 classes do projeto;
- latência média de inferência por imagem;
- imagens anotadas de amostra em docs/amostras_anotadas/ (para o vídeo).

Saída: docs/avaliacao-resultados.json + tabela impressa no terminal.
Uso:  python scripts/evaluate.py
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from ultralytics import YOLO

MODEL_PATH = "yolo11n.pt"
TARGET_CLASSES = [
    "person", "bicycle", "car", "motorcycle", "bus", "truck",
    "dog", "cat", "chair", "bottle", "laptop", "cell phone",
]
ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "docs" / "avaliacao-resultados.json"
SAMPLES_DIR = ROOT / "docs" / "amostras_anotadas"


def main() -> None:
    model = YOLO(MODEL_PATH)

    # 1) Métricas oficiais (mAP) sobre o COCO128
    metrics = model.val(data="coco128.yaml", imgsz=640, verbose=False)
    names = metrics.names  # {id: nome}
    ap50_by_class: dict[str, float] = {}
    for idx, class_id in enumerate(metrics.box.ap_class_index):
        class_name = names[int(class_id)]
        if class_name in TARGET_CLASSES:
            ap50_by_class[class_name] = round(float(metrics.box.ap50[idx]), 4)

    # 2) Latência e amostras anotadas nas imagens do COCO128
    from ultralytics import settings

    images_dir = Path(settings["datasets_dir"]) / "coco128" / "images" / "train2017"
    images = sorted(images_dir.glob("*.jpg"))[:32]
    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)

    model.predict(str(images[0]), verbose=False)  # warm-up
    start = time.perf_counter()
    total_detections = 0
    for i, img in enumerate(images):
        results = model.predict(str(img), conf=0.25, verbose=False)
        total_detections += sum(len(r.boxes) for r in results)
        if i < 6:
            results[0].save(str(SAMPLES_DIR / f"amostra_{i + 1}.jpg"))
    latency_ms = (time.perf_counter() - start) * 1000 / len(images)

    report = {
        "modelo": MODEL_PATH,
        "dataset_avaliacao": "COCO128 (128 imagens rotuladas do COCO 2017)",
        "map50_geral": round(float(metrics.box.map50), 4),
        "map50_95_geral": round(float(metrics.box.map), 4),
        "ap50_classes_do_projeto": ap50_by_class,
        "latencia_media_ms_por_imagem": round(latency_ms, 1),
        "imagens_latencia": len(images),
        "deteccoes_nas_imagens_de_latencia": total_detections,
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"mAP50 geral: {report['map50_geral']:.4f} | mAP50-95: {report['map50_95_geral']:.4f}")
    print(f"Latência média: {latency_ms:.1f} ms/imagem ({len(images)} imagens)")
    print("\nAP50 por classe do projeto:")
    for class_name in TARGET_CLASSES:
        value = ap50_by_class.get(class_name)
        print(f"  {class_name:<12} {value if value is not None else 'sem instâncias no COCO128'}")
    print(f"\nResultados salvos em {OUT_JSON}")
    print(f"Amostras anotadas em {SAMPLES_DIR}")


if __name__ == "__main__":
    main()
