"""Testes da preparação do dataset de EPI (remapeamento de classes)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from prepare_dataset import read_names, remap_label_lines


def test_remap_descarta_undefined_e_reindexa():
    # Classes originais: 0=Helmet, 1=Undefined, 2=Vest -> manter 0 e 2,
    # que viram 0 e 1 no dataset final.
    lines = [
        "0 0.500 0.500 0.200 0.200",
        "1 0.100 0.100 0.050 0.050",
        "2 0.300 0.700 0.150 0.250",
    ]
    result = remap_label_lines(lines, {0: 0, 2: 1})
    assert result == [
        "0 0.500 0.500 0.200 0.200",
        "1 0.300 0.700 0.150 0.250",
    ]


def test_read_names_formato_lista(tmp_path):
    yaml_file = tmp_path / "data.yaml"
    yaml_file.write_text("names: ['Helmet', 'Vest', 'Undefined']\nnc: 3\n", encoding="utf-8")
    assert read_names(yaml_file) == ["Helmet", "Vest", "Undefined"]
