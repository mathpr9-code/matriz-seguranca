# CLAUDE.md — Matriz de Segurança

Regras para qualquer agente de código que trabalhe neste repositório.

## Commits — regra obrigatória

Todo commit deste repositório sai com a identidade do Matheus:
- autor e committer: Matheus Pereira Ribeiro <247633548+mathpr9-code@users.noreply.github.com>
- antes do primeiro commit da sessão, conferir com git config user.name e git config user.email;
  se estiver diferente, configurar no repositório com git config user.name e git config user.email
- sem linha de co-autoria (Co-Authored-By), sem link de sessão e sem assinatura de
  ferramenta na mensagem de commit nem na descrição de PR; o único nome no commit é o do autor;
- mensagem de commit em português, dizendo o que mudou e por quê.

## Como editar a matriz

- A fonte de verdade é a página do Notion "Matriz de Segurança de Plataformas". Mudança feita aqui é feita também lá, no mesmo dia.
- Nada que identifique plataforma real, cliente, rota, cookie ou achado de revisão entra neste repositório público.
- O quadro é gerado por scripts/diagramas/quadro_matriz.py; a fonte é o .excalidraw.json, o PNG é só prévia.
