# AGENTS.md — Matriz de Segurança

Regras deste repositório para qualquer agente de código (Claude Code, Codex, Cursor e outros). O detalhe fica nos
arquivos do mapa, no fim.

Este repositório é a Matriz de Segurança usada pelo framework de plataformas, pelo MP-AI e pelo framework de
chatbot. Não é uma plataforma.

## Como trabalhar

- Fale sempre em português com o Matheus.
- A fonte de verdade é a página do Notion "Matriz de Segurança de Plataformas". Mudança feita aqui é feita também
  lá, no mesmo dia.
- Nada que identifique plataforma real, cliente, rota, cookie ou achado de revisão entra neste repositório público.
  Isso fica no repositório privado da plataforma, em `docs/seguranca/`.
- Mudou `matriz-de-seguranca.md`: rode `python scripts/gerar_modelo.py` no mesmo commit. O ID de cada controle
  (A-01, B1-03, S-07) vem da ordem na tabela: controle novo entra no fim da tabela da seção, para não renumerar
  os outros.
- O quadro é gerado por `scripts/diagramas/quadro_matriz.py`; a fonte é o `.excalidraw.json`, o PNG é só prévia.

## Commits — regra obrigatória

Todo commit deste repositório sai com a identidade do Matheus:
- autor e committer: Matheus Pereira Ribeiro <247633548+mathpr9-code@users.noreply.github.com>
- antes do primeiro commit da sessão, conferir com git config user.name e git config user.email;
  se estiver diferente, configurar no repositório com git config user.name e git config user.email
- co-autoria também no nome do Matheus: a mensagem termina com a linha
  Co-Authored-By: Matheus Pereira Ribeiro <247633548+mathpr9-code@users.noreply.github.com>;
  nenhum outro nome, nenhuma linha de co-autoria do agente, sem link de sessão e sem
  assinatura de ferramenta, na mensagem de commit e na descrição de PR;
- mensagem de commit em português, dizendo o que mudou e por quê.

## Segredos

- Nenhum token, chave, cookie ou senha entra em documento, exemplo ou commit, nem mascarado pela metade.

## Onde está cada coisa

| Assunto | Arquivo |
| --- | --- |
| A matriz completa: seções A a T, controles, prioridades, cobertura OWASP e ANPD | `matriz-de-seguranca.md` |
| Modelo da matriz preenchida, que cada plataforma copia para `docs/seguranca/matriz.md` | `modelos/matriz-da-plataforma.md` |
| Modelo da revisão assinada (seção L) | `modelos/revisao.md` |
| Modelo do registro de evidência | `modelos/evidencia.md` |
| Modelo do modelo de ameaças | `modelos/modelo-de-ameacas.md` |
| Gerador do modelo da matriz | `scripts/gerar_modelo.py` |
| Quadro e gerador | `diagramas/`, `scripts/diagramas/` |
| Como se aplica numa plataforma | `README.md` |
