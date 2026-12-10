# Cronograma de sprints e branches

Cronograma proposto pela professora (slide da aula). Regra do projeto: **pelo menos uma branch e um commit por sprint**, com o commit do checkpoint dentro da janela do sprint. Ao fim de cada sprint, a branch do sprint é mergeada na `develop`; a `main` só recebe o merge final no Sprint 5.

| Sprint | Janela | Entregável (checkpoint) | Branch | Commit do checkpoint |
|---|---|---|---|---|
| 1 — Setup e Dados | 10/12/2026 → 17/12/2026 | Kanban público configurado; repo GitHub com `develop`; dataset ≥10 classes definido e validado | `sprint-01-setup-e-dados` | `docs/sprint-01.md` + avaliação do dataset (COCO128) |
| 2 — Modelo Treinado | 17/12/2026 → 28/01/2027 | Fine-tuning do YOLO concluído, pesos `.pt` salvos e métricas validadas | `sprint-02-modelo-treinado` | `models/cena-segura-best.pt` + `docs/metricas-finetuning.json` |
| 3 — API Funcional | 28/01/2027 → 04/02/2027 | FastAPI com `POST /detect` (UploadFile) retornando JSON estruturado | `sprint-03-api-funcional` | validação da API no PC (testes/ajustes do endpoint) |
| 4 — Integração e Revisão | 04/02/2027 → 11/02/2027 | Merges finalizados na `develop`; Kanban revisado (movimentação e responsáveis); testes com imagens variadas | `sprint-04-integracao-e-revisao` | evidências de testes com imagens variadas |
| 5 — Entrega Final | 11/02/2027 → 18/02/2027 | Merge final na `main`; README completo; vídeo pitch ≤7 min; submissão dos 3 links no AVA | `sprint-05-entrega-final` | merge final + links (vídeo/Trello) no README |

Notas:
- O repositório sobe uma sprint de cada vez: cada branch `sprint-*` nasce no início da sua janela, a partir da `develop`, e é mergeada de volta ao fechar o sprint. Branches `feature/*` podem ser usadas dentro de cada sprint para organizar tarefas (GitFlow).
- O commit de checkpoint de cada sprint deve cair dentro da janela do sprint — é a evidência de cadência do cronograma.
- Depois da submissão no AVA (Sprint 5), nenhum push até sair a nota: a última atualização do GitHub conta como data de entrega. O AVA fecha em 19/02/2027 às 22:00; o alvo é submeter até 18/02.
