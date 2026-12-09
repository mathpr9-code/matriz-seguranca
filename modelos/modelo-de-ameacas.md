# Modelo de ameaças — <nome da plataforma>

> Modelo para `docs/seguranca/modelo-de-ameacas.md` da plataforma (Fase 0 do framework de
> plataformas; controle A-02 da matriz). Segue as quatro perguntas do OWASP Threat Modeling:
> o que estamos construindo, o que pode dar errado, o que vamos fazer a respeito, fizemos um
> bom trabalho. É revisado a cada mudança de arquitetura, integração ou operação crítica, não
> uma vez só. Nunca registrar valor de segredo ou dado pessoal real.

| Campo | Valor |
| --- | --- |
| Plataforma | <nome> |
| Versão do quadro | `docs/architecture/diagrams/canvas-plataforma.excalidraw.json` em <commit> |
| Última revisão | <AAAA-MM-DD> · <nome> |

## 1. O que estamos construindo

- **Ativos:** <dados pessoais, financeiros, credenciais, estoque, preços, contas de cliente>
- **Atores:** <papéis legítimos, suporte, admin, integrações, atacante externo, usuário de outro tenant>
- **Fronteiras de confiança:** <navegador → borda → backend → banco; webhooks de terceiros; workers>
- **Fonte autoritativa de cada dado:** <preço vem do ERP; total calculado no servidor>
- **Operações críticas:** <pedido, pagamento, exportação, troca de papel, exclusão>

## 2. O que pode dar errado

| Fronteira ou fluxo | Ameaça | Impacto | Probabilidade | Seção da matriz |
| --- | --- | --- | --- | --- |
| <navegador → API> | <troca de ID de pedido de outro tenant> | <alto> | <média> | D, S |

## 3. O que vamos fazer a respeito

| Ameaça | Controle | ID na matriz | Teste que prova |
| --- | --- | --- | --- |
| <troca de ID> | <autorização por tenant no servidor + RLS> | D-03, E-01 | `SEC-D-03-001` |

## 4. Fizemos um bom trabalho?

- [ ] Toda fronteira do quadro tem ao menos uma ameaça analisada.
- [ ] Toda ameaça alta tem controle com ID na matriz e teste na suíte.
- [ ] Revisado depois da última mudança de arquitetura (data acima).
