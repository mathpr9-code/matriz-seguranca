# Evidência — <ID do controle> — <AAAA-MM-DD>

> Modelo do registro de evidência (README, seção 7). Copie para
> `docs/seguranca/evidencias/AAAA-MM-DD-<ID>.md` da plataforma, um arquivo por controle testado.
> "Está implementado" sem teste não conta, e observação não é conformidade (seção T.2 da matriz).
> Nunca registrar valor de token, cookie, senha, chave ou dado pessoal real.

```
Controle:   <ID> · <nome do controle> (<P0/P1/P2/P3>)
Ambiente:   <staging> · build <hash>
Teste:      <ferramenta e método>, <contas e dados fictícios usados>, <quantidade de requisições>
Resultado:  <o que aconteceu na resposta E no estado gravado: banco, evento, log>
Evidência:  <arquivo sanitizado anexado ou consulta de conferência>
Status:     <Conforme / Não conforme> · <AAAA-MM-DD> · revisor: <nome>
Regressão:  caso SEC-<ID>-<nnn> na suíte de erros
```

## Exemplo

```
Controle:   D-03 · BOLA/IDOR (P0)
Ambiente:   staging · build a1b2c3d
Teste:      Burp + Autorize, sessão do tenant A refeita com o token do B, 42 requisições
Resultado:  42 de 42 negadas (403/404); nenhuma linha alterada no banco
Evidência:  export do Autorize sanitizado + consulta de conferência no banco
Status:     Conforme · 03/12/2026 · revisor: Matheus
Regressão:  caso SEC-D-03-001 na suíte de erros
```
