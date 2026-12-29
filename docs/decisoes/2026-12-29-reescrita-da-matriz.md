# Decisão: reescrita ampla da Matriz de Segurança (29/12/2026)

**Contexto.** Na regeneração de uma plataforma, a Matriz validou o login e as permissões, mas sem critério suficiente: foram necessárias cerca de dez barreiras de autenticação e permissão que a Matriz não exigia. O cruzamento da Matriz com o OWASP ASVS 5.0 e o WSTG (`docs/mapa-cobertura-asvs-wstg.md`) confirmou o padrão: dos 345 requisitos do ASVS, 56 cobertos, 71 parciais, 167 sem controle, 51 candidatos a não se aplicar.

**Decidido pelo Matheus:**

1. **Nível-alvo.** A Matriz passa a exigir todo o L1 e o L2 do ASVS 5.0. O L3 entra só onde o risco pede: autenticação de administrador, dinheiro, dado sensível.
2. **Profundidade.** Controle P0 ou P1 que depende de teste ganha critério verificável (valor, regra ou roteiro de ataque com ferramenta, passos e resultado esperado), no padrão do B1-13. Os 71 parciais viram critério na linha existente, sem linha nova.
3. **Seções novas, no fim, sem renumerar:** U. Tokens, OAuth e identidade federada; V. Redes e protocolos; W. Pessoas, contas e continuidade. O restante entra no fim das seções C, F, G, H, J e das demais que couberem.
4. **Seção E** passa a se chamar "Banco de dados (Postgres)". O que é específico de provedor vira nota; os IDs não mudam.
5. **Não se aplica.** Os 51 candidatos (WebRTC, LDAP, SAML, memória não gerenciada, requisitos do provedor de identidade) entram na Matriz como "não se aplica, com motivo", não como omissão.
6. **Monitoramento.** Cada teste da seção R tem alerta correspondente na seção J; ataque que passa sem alerta reprova o controle. A plataforma de monitoramento é projeto à parte; a Matriz define o que cada plataforma emite.
7. **Ordem do trabalho.** (1) reescrever a Matriz; (2) atualizar Notion, README, modelo e quadro no mesmo dia; (3) laboratório no Kali com os roteiros de ataque; (4) regenerar as plataformas próprias com a Matriz nova, incluindo resíduo de no-code e testes automáticos. O laboratório e as regenerações têm planos próprios.

**Fora desta decisão.** Toda afirmação sobre ferramenta, lei ou produto que entrar na Matriz vem de fonte oficial consultada na hora, com link na seção Referências.
