# Publicar no GitHub (rodar no PC)

O repositório foi **limpo e reiniciado no Sprint 1**: o histórico antigo (com entregas de sprints futuros adiantadas) foi substituído por um histórico que sobe **uma sprint de cada vez**, conforme o cronograma. O trabalho dos sprints seguintes está preservado localmente e entra nas suas janelas.

Para publicar a limpeza:

1. Renomeie a pasta antiga `C:\cena-segura-api` para `C:\cena-segura-api-antiga` (não apague ainda) e extraia o zip novo em `C:\cena-segura-api`.
2. Abra a pasta nova no VS Code e, no terminal (PowerShell), rode:

```powershell
git push -u origin main develop sprint-01-setup-e-dados --force
git push origin --delete feature/api-setup feature/yolo-evaluation feature/docs sprint-02-modelo-treinado sprint-03-api-funcional
```

(Se alguma branch da lista de exclusão não existir no remoto, o Git avisa e segue — sem problema.)

3. Confira no GitHub: devem restar só `main`, `develop` e `sprint-01-setup-e-dados`, com o README do Sprint 1.

Daqui para frente, cada sprint sobe na sua janela: branch `sprint-NN-...` a partir da `develop`, pelo menos um commit de checkpoint dentro do período, merge na `develop` ao fechar o sprint. O merge final na `main` acontece no Sprint 5. Depois da submissão no AVA, nenhum push até sair a nota.
