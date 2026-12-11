# Sprint 1 — Setup e Dados (10/12/2026 → 17/12/2026)

Checkpoint: quadro Kanban público configurado, repositório GitHub com branch `develop` criada e dataset (≥10 classes) definido e validado.

## Repositório GitHub ✔
- Público: https://github.com/renatof7/senai-cena-segura-api
- Branches neste sprint: `main` (padrão), `develop` e `sprint-01-setup-e-dados`.
- O repositório sobe uma sprint de cada vez: as branches dos sprints seguintes nascem nas suas janelas (ver `docs/SPRINTS.md`).

## Dataset definido e validado ✔
- **Fonte:** [Construction Site Safety](https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety) (Roboflow Universe, CC BY 4.0), versão 30 (raw images) — 717 imagens (521 treino, 114 validação, 82 teste).
- **25 classes:** Excavator, Gloves, Hardhat, Ladder, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest, Person, SUV, Safety Cone, Safety Vest, bus, dump truck, fire hydrant, machinery, mini-van, sedan, semi, trailer, truck and trailer, truck, van, vehicle, wheel loader.
- **Validação executada:** `scripts/prepare_dataset.py` processou o zip baixado e gerou `docs/dataset-report.json` — 25 classes confirmadas no `data.yaml`, splits 521/114/82 e instâncias por classe (Person 1.148; Safety Cone 600; NO-Safety Vest 582; Hardhat 574; NO-Mask 491; Safety Vest 424; NO-Hardhat 402; Gloves 296; Mask 202; subtipos de veículo raros: bus 1, semi/mini-van/truck 7).
- **Decisões registradas:** (1) o COCO foi descartado como dataset de treinamento porque o YOLO11n já vem pré-treinado nele e ele não contém classes de EPI; (2) o primeiro candidato de EPI (Mining Safety) foi descartado na validação — a descrição prometia 13 classes, mas os dados reais tinham só 6; a contagem passou a ser confirmada nos dados estruturados e no `data.yaml`; (3) no Sprint 2, os subtipos raros de veículo serão agrupados na classe `vehicle` para o treino (15 classes finais).
- **Baseline:** YOLO11n pré-treinado avaliado no COCO128 — mAP50 **0,674**, mAP50-95 **0,506** (`docs/avaliacao-resultados.json`, amostras em `docs/amostras_anotadas/`). Ele detecta objetos genéricos, mas não EPIs: é o baseline que o fine-tuning precisa superar nas classes do problema.

## Quadro Kanban ✔
- Quadro público no Trello: https://trello.com/b/Dfk9tXMe/cenasegura-projeto-avaliativo-modulo-2-senai
- Colunas Backlog, To Do, Doing, Blocked, Review e Done; cards por sprint com responsável (Renato) e prazos de cada sprint, nas posições reais de progresso.
- Compartilhado com a tutora (natalia.arruda@edu.sc.senai.br, membro do quadro) e link no README.
