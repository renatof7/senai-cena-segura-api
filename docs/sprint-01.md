# Sprint 1 — Setup e Dados (10/12/2026 → 17/12/2026)

Checkpoint: quadro Kanban público configurado, repositório GitHub com branch `develop` criada e dataset (≥10 classes) definido e validado.

## Repositório GitHub ✔
- Público: https://github.com/renatof7/senai-cena-segura-api
- Branches neste sprint: `main` (padrão), `develop` e `sprint-01-setup-e-dados`.
- O repositório sobe uma sprint de cada vez: as branches dos sprints seguintes nascem nas suas janelas (ver `docs/SPRINTS.md`).

## Dataset definido e validado ✔
- **Fonte:** [Mining Safety — PPE Detection](https://universe.roboflow.com/mathimalardesingu/cv-cbi-mining-safety-t9phd) (Roboflow Universe, licença MIT) — 7.444 imagens de ambientes industriais com EPIs anotados.
- **12 classes utilizadas:** Helmet, Vest, Gloves, Goggles, Mask, Boots, Ear-Protection, No-Helmet, No-Vest, No-Gloves, No-Mask, No-Boots (a classe "Undefined" do original é descartada na preparação).
- **Decisão registrada:** o COCO foi descartado como dataset de treinamento porque o YOLO11n já vem pré-treinado nele e ele não contém classes de EPI — treinar de novo no COCO ensinaria pouco ao modelo. O dataset de EPI faz o fine-tuning aprender classes novas (proteção e violações), que é o aprendizado medido no Sprint 2.
- **Validação/baseline:** YOLO11n pré-treinado avaliado no COCO128 — mAP50 **0,674**, mAP50-95 **0,506** (`docs/avaliacao-resultados.json`, amostras em `docs/amostras_anotadas/`). Ele detecta objetos genéricos, mas não EPIs: é o baseline que o fine-tuning precisa superar nas classes do problema.
- **Preparação:** `scripts/prepare_dataset.py` processa o export YOLOv8 do Roboflow e gera `docs/dataset-report.json` (imagens por split, instâncias por classe).

## Quadro Kanban ✔
- Quadro público no Trello: https://trello.com/b/Dfk9tXMe/cenasegura-projeto-avaliativo-modulo-2-senai
- Colunas Backlog, To Do, Doing, Blocked, Review e Done; cards por sprint com responsável (Renato) e prazos de cada sprint, nas posições reais de progresso.
- Compartilhado com a tutora (natalia.arruda@edu.sc.senai.br, membro do quadro) e link no README.
