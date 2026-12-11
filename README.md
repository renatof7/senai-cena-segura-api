# CenaSegura API

**CenaSegura** é um microsserviço de monitoramento de segurança do trabalho: a partir de uma foto de câmera, ele detecta o uso de **EPIs** (equipamentos de proteção individual) e as **violações** (trabalhador sem capacete, sem colete etc.) em ambientes industriais — a base para alertas automáticos de não conformidade e auditoria visual de segurança.

Projeto Avaliativo do Módulo 2 do curso **Machine Learning Clássico e Visão Computacional Aplicada** (SENAI/SC), desenvolvido em sprints. Este repositório está no **Sprint 1 — Setup e Dados**; o cronograma completo está em [`docs/SPRINTS.md`](docs/SPRINTS.md).

## Problema resolvido

Acidentes de trabalho frequentemente envolvem EPI ausente ou mal utilizado, e a fiscalização manual por câmeras não escala: alguém precisaria assistir às imagens o tempo todo para flagrar um trabalhador sem capacete ou sem colete. O CenaSegura automatiza essa leitura detectando 25 classes em três grupos:

- **EPIs em uso:** Hardhat (capacete), Safety Vest (colete), Mask (máscara), Gloves (luvas)
- **Violações:** NO-Hardhat, NO-Mask, NO-Safety Vest
- **Contexto do canteiro:** Person, Safety Cone, Ladder, Excavator, machinery, wheel loader, fire hydrant e veículos (vehicle, SUV, sedan, van, mini-van, bus, truck, dump truck, semi, trailer, truck and trailer)

Uma detecção de classe "NO-*" é o sinal de alerta: indica um trabalhador sem o equipamento obrigatório. As classes de contexto permitem relacionar o alerta ao entorno (pessoa perto de máquina, veículo em área de obra etc.).

## Dataset (Sprint 1)

- **Fonte:** [Construction Site Safety](https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety) (Roboflow Universe, projeto oficial do Roboflow, licença CC BY 4.0), versão 30 (raw images) — 717 imagens reais de canteiros de obras com bounding boxes anotadas (521 treino, 114 validação, 82 teste).
- **Classes (25):** Excavator, Gloves, Hardhat, Ladder, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest, Person, SUV, Safety Cone, Safety Vest, bus, dump truck, fire hydrant, machinery, mini-van, sedan, semi, trailer, truck and trailer, truck, van, vehicle, wheel loader.
- **Validação:** `scripts/prepare_dataset.py` processou o export YOLOv8 e gerou `docs/dataset-report.json` com imagens por split e instâncias por classe. As classes centrais do problema têm centenas de instâncias (Person 1.148, Safety Cone 600, NO-Safety Vest 582, Hardhat 574, NO-Mask 491, Safety Vest 424, NO-Hardhat 402, Gloves 296, Mask 202); alguns subtipos de veículo são raros (bus 1, semi 7, mini-van 7, truck 7) — no Sprint 2, o plano é agrupar os subtipos raros de veículo na classe `vehicle` para o treino, mantendo 15 classes finais.
- **Decisão registrada:** o primeiro dataset candidato (Mining Safety) foi descartado na validação — a descrição prometia 13 classes, mas os dados reais tinham só 6, abaixo do mínimo do enunciado. A contagem de classes deste dataset foi confirmada nos dados estruturados e no `data.yaml` baixado.
- **Por que não treinar no COCO?** O YOLO11n já vem pré-treinado no COCO, que não contém classes de EPI — treinar de novo no mesmo COCO ensinaria pouco ao modelo. O fine-tuning neste dataset faz o modelo aprender classes novas: é o aprendizado real medido no Sprint 2.
- **Baseline:** o modelo pré-treinado foi avaliado no COCO128 com `scripts/evaluate.py` — mAP50 **0,674**, mAP50-95 **0,506**, latência média de 134 ms/imagem em CPU. Resultados em `docs/avaliacao-resultados.json` e amostras anotadas em `docs/amostras_anotadas/`. Ele detecta objetos genéricos, mas não reconhece EPIs nem violações: é o baseline que o fine-tuning precisa superar nas classes do problema.

## Modelo de IA

- **Arquitetura:** YOLO11n (Ultralytics), pré-treinado no COCO como ponto de partida (transfer learning).
- **Sprint 2:** fine-tuning no dataset de EPI (com os subtipos raros de veículo agrupados em `vehicle`, 15 classes de treino), gerando o peso `models/cena-segura-best.pt` e as métricas validadas.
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
