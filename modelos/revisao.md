# Revisão de segurança — <nome da plataforma> — <gate>

> Modelo da revisão assinada (seção "Quem revisa" e seção L da matriz). Copie para
> `docs/seguranca/revisoes/AAAA-MM-DD-<gate>.md` da plataforma, um arquivo por revisão.
> A revisão é feita em sessão separada da construção, sem o agente de código que escreveu o
> projeto. Nunca registrar valor de token, cookie, senha, chave ou dado pessoal real.

| Campo | Valor |
| --- | --- |
| Plataforma | <nome> |
| Gate | Etapa 0 (desenho) · Fase 9 (antes de produção) · mudança de permissão, conector, fonte ou escrita |
| Ambiente avaliado | <staging / produção> |
| Build, commit ou deploy | <hash> |
| Versão do quadro | `docs/architecture/diagrams/canvas-plataforma.excalidraw.json` em <commit> |
| Versão da matriz | <commit do matriz-seguranca> |
| Revisor de segurança | <nome> · <AAAA-MM-DD> · sessão separada da construção |
| Dono do projeto | <nome> · aceita ou recusa · não pode dispensar P0 |

## Seções avaliadas

| Seção | Ativada por | Controles P0 | P0 conformes | P0 não conformes |
| --- | --- | --- | --- | --- |
| <letra> | <peça do canvas ou "sempre"> | <n> | <n> | <n> |

## P0 conferidos com evidência

| ID | Controle | Status | Evidência (`docs/seguranca/evidencias/`) |
| --- | --- | --- | --- |
| <D-03> | <BOLA/IDOR> | Conforme | `<AAAA-MM-DD>-D-03.md` |

## Achados, por risco

| ID | Achado (sem rota real em documento público) | Prioridade | Correção | Responsável | Prazo | Caso na suíte | Reteste |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <ID> | <descrição sanitizada> | P0 | <ação> | <nome> | <data> | `SEC-<ID>-001` | <data e resultado> |

## P1 pendentes

| ID | Controle | Mitigação documentada | Prazo |
| --- | --- | --- | --- |

## Riscos residuais aceitos

| Risco | Por que se aceita | Quem aprovou | Até quando |
| --- | --- | --- | --- |

## Resultado

- [ ] Nenhum P0 não conforme (P0 não conforme bloqueia o release).
- [ ] Todo P1 corrigido, ou mitigado por escrito e aceito.
- [ ] Todo achado tem caso na suíte de erros antes da correção.
- [ ] Evidências sanitizadas: nenhum token, cookie, senha, chave ou dado pessoal real.

**Decisão:** <aprovado / aprovado com pendências P1 / reprovado>

Revisor: <nome> · <AAAA-MM-DD>  
Dono do projeto: <nome> · <AAAA-MM-DD>
