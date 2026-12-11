# CenaSegura API

**CenaSegura** é um microsserviço de monitoramento de segurança do trabalho: a partir de uma foto de câmera, ele detecta o uso de **EPIs** (equipamentos de proteção individual) e as **violações** (trabalhador sem capacete, sem colete etc.) em ambientes industriais — a base para alertas automáticos de não conformidade e auditoria visual de segurança.

Projeto Avaliativo do Módulo 2 do curso **Machine Learning Clássico e Visão Computacional Aplicada** (SENAI/SC), desenvolvido em sprints. Este repositório está no **Sprint 1 — Setup e Dados**; o cronograma completo está em [`docs/SPRINTS.md`](docs/SPRINTS.md).

## Problema resolvido

Acidentes de trabalho frequentemente envolvem EPI ausente ou mal utilizado, e a fiscalização manual por câmeras não escala: alguém precisaria assistir às imagens o tempo todo para flagrar um trabalhador sem capacete ou sem colete. O CenaSegura automatiza essa leitura detectando 12 classes em dois grupos:

- **EPIs em uso:** Helmet (capacete), Vest (colete), Gloves (luvas), Goggles (óculos), Mask (máscara), Boots (botas), Ear-Protection (proteção auricular)
- **Violações:** No-Helmet, No-Vest, No-Gloves, No-Mask, No-Boots

Uma detecção de classe "No-*" é o sinal de alerta: indica um trabalhador sem o equipamento obrigatório.

## Dataset (Sprint 1)

- **Fonte:** [Mining Safety — PPE Detection](https://universe.roboflow.com/mathimalardesingu/cv-cbi-mining-safety-t9phd) (Roboflow Universe, licença MIT) — 7.444 imagens de ambientes industriais com EPIs anotados em bounding boxes, em condições variadas de iluminação, ângulo e posição dos trabalhadores.
- **Classes (12 utilizadas):** Helmet, Vest, Gloves, Goggles, Mask, Boots, Ear-Protection, No-Helmet, No-Vest, No-Gloves, No-Mask, No-Boots (a classe "Undefined" do dataset original é descartada na preparação).
- **Por que não treinar no COCO?** O YOLO11n já vem pré-treinado no COCO, que não contém classes de EPI — treinar de novo no mesmo COCO ensinaria pouco ao modelo. O fine-tuning neste dataset faz o modelo aprender classes novas: é o aprendizado real medido no Sprint 2.
- **Preparação:** `scripts/prepare_dataset.py` processa o export YOLOv8 do Roboflow, descarta "Undefined", remapeia os rótulos e gera `docs/dataset-report.json`.
- **Baseline:** o modelo pré-treinado foi avaliado no COCO128 com `scripts/evaluate.py` — mAP50 **0,674**, mAP50-95 **0,506**, latência média de 134 ms/imagem em CPU. Resultados em `docs/avaliacao-resultados.json` e amostras anotadas em `docs/amostras_anotadas/`. Ele detecta objetos genéricos, mas não reconhece EPIs nem violações: é o baseline que o fine-tuning precisa superar nas classes do problema.

## Modelo de IA

- **Arquitetura:** YOLO11n (Ultralytics), pré-treinado no COCO como ponto de partida (transfer learning).
- **Sprint 2:** fine-tuning no dataset de EPI, gerando o peso `models/cena-segura-best.pt` e as métricas validadas.
- **Sprint 3:** API FastAPI com `POST /detect` recebendo imagem (UploadFile) e retornando JSON com classe, confiança e bounding box.

## Como executar (Sprint 1)

Pré-requisito: Python 3.10+.

```bash
git clone https://github.com/renatof7/senai-cena-segura-api.git
cd senai-cena-segura-api
python -m venv .venv
.venv\Scripts\activate        # Windows (PowerShell)
pip install -r requirements.txt
python scripts/evaluate.py    # reproduz a avaliação baseline no COCO128
pytest -q                     # testes da preparação do dataset
```

## Gestão do projeto

- **Sprints e branches:** uma branch `sprint-NN-...` por sprint, com pelo menos um commit de checkpoint dentro da janela do sprint; merges na `develop` ao fim de cada sprint e merge final na `main` no Sprint 5. Detalhes em `docs/SPRINTS.md`.
- **Kanban (Trello):** [CenaSegura — Projeto Avaliativo Módulo 2 (SENAI)](https://trello.com/b/Dfk9tXMe/cenasegura-projeto-avaliativo-modulo-2-senai) — quadro público, compartilhado com a tutora.
- **Checkpoint do Sprint 1:** `docs/sprint-01.md`.

## Autor

Renato Ferreira de Sousa — Projeto Avaliativo Módulo 2, SENAI/SC.
