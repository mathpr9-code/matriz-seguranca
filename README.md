# Matriz de Segurança

**Como protejo e provo a segurança de cada plataforma que construo.** A arquitetura escolhida ativa as seções da matriz. Cada controle diz o que testar, com qual ferramenta, o que conta como aprovado e que evidência fica guardada. Nada vai para produção sem a revisão assinada.

> **In English.** The security matrix I apply to every web platform and AI agent I build. The chosen architecture switches on the sections that apply. For each layer a request goes through (browser, edge, identity, APIs and server actions, business rules, data, async services, AI agents), the matrix states the attacks, the required controls and how each control is proven: the tool (Burp Suite with Repeater, Intruder and Autorize, ZAP, Gobuster, sqlmap, Semgrep, gitleaks, pgTAP, TestSprite, promptfoo, garak, OpenSSL 3.5), the pass condition and the evidence kept. It adds a cryptographic inventory with a post-quantum migration plan, a CI pipeline and a signed review gate, and maps to OWASP Top 10:2025, OWASP API Top 10, OWASP LLM and Agentic Top 10 2026, OWASP MCP Top 10, NIST FIPS 203–205 and Brazil's LGPD. Each platform copies ready-to-fill templates into its own private repository (the matrix with a stable ID per control, a threat model, an evidence record and the signed review), and a first-review plan (section T) turns what was only observed, such as a request seen in DevTools, into verifiable actions.

A matriz nasceu do trabalho com clientes: cada controle entrou porque um projeto real precisou dele, e ela muda quando o cenário muda, como aconteceu com a criptografia pós-quântica.

**Autor:** Matheus Pereira Ribeiro · revisão de 12/12/2026 · licença [CC BY 4.0](LICENSE)

---

## Sumário

1. [Como aplico numa plataforma](#1-como-aplico-numa-plataforma)
2. [O quadro](#2-o-quadro)
3. [Como provo, camada por camada](#3-como-provo-camada-por-camada)
4. [Pipeline: o que roda sozinho](#4-pipeline-o-que-roda-sozinho)
5. [Criptografia e pós-quântica](#5-criptografia-e-pós-quântica)
6. [Caixa de ferramentas](#6-caixa-de-ferramentas)
7. [Evidência: como um controle é registrado](#7-evidência-como-um-controle-é-registrado)
8. [Prioridade e gate](#8-prioridade-e-gate)
9. [Como usar este repositório](#9-como-usar-este-repositório)
10. [Família MP AI Platform](#10-família-mp-ai-platform)

---

## 1. Como aplico numa plataforma

A segurança não é uma auditoria antes do deploy. Ela começa no desenho e acompanha cada fase:

1. **Desenhar.** Na Etapa 0 do [Framework de Plataformas](https://github.com/mathpr9-code/framework-plataformas): canvas, fronteiras de confiança, modelo de ameaças e classificação dos dados.
2. **Ativar as seções.** A a J, V (redes e protocolos) e W (pessoas, contas e continuidade) valem sempre. As demais entram pela arquitetura: IA ativa K, fila ativa M, mais de um serviço ativa N, cache ou importação ativa O, dado pessoal ativa P, painel admin ativa Q, deploy público ativa R, fluxo que muda estado ativa S, JWT ou login com provedor externo ativa U. A primeira revisão de uma plataforma, ou uma reavaliação com pendências, ativa T.
3. **Construir com os P0.** Cada fase traz os controles dela: o banco nasce com RLS, a API nasce negando por padrão, a chave nasce no cofre.
4. **Provar.** Os testes da seção 3 rodam em staging, com contas e dados fictícios. Cada controle ganha um registro de evidência (seção 7).
5. **Revisão assinada.** Em sessão separada da construção, sem o agente de código que escreveu o projeto. P0 não conforme bloqueia o release.
6. **Operar e reavaliar.** Pessoas e contas protegidas (fator resistente a phishing em toda conta administrativa, ponto único de falha com segunda via, security.txt, saída de cliente com eliminação conferida), catálogo de eventos de segurança, alerta por classe de ataque (ataque sem alerta reprova), iscas, logs em sistema separado, plano de incidente e nova revisão a cada mudança de permissão, conector, fonte de dados ou operação de escrita.

## 2. O quadro

![Matriz de Segurança — como aplico em cada plataforma](diagramas/quadro-matriz.png)

O arquivo editável é [`diagramas/quadro-matriz.excalidraw.json`](diagramas/quadro-matriz.excalidraw.json) (abre no VS Code com a extensão Excalidraw ou em excalidraw.com); a imagem é só a prévia, gerada por [`scripts/diagramas/quadro_matriz.py`](scripts/diagramas/quadro_matriz.py).

## 3. Como provo, camada por camada

Regra para todos os testes: só no que é meu ou com autorização escrita, em staging, com duas contas e dois tenants fictícios (A e B), e o resultado conferido **na resposta e no banco**. Uma mensagem de erro na tela não prova que nada mudou.

### 3.1 Navegador · seção G

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| XSS refletido e armazenado | Burp Repeater e scan ativo do ZAP, payload em todo campo e parâmetro | O payload volta codificado; nada executa, nem no HTML, nem no JSON, nem no payload RSC |
| Sinks de DOM | Semgrep (regras para `innerHTML`, `dangerouslySetInnerHTML`, `eval`) | Zero achado sem justificativa escrita |
| CSP efetiva | ZAP baseline e console do DevTools | `script-src` sem `unsafe-inline`; violação aparece bloqueada, não só reportada |
| CSRF | Burp: ação que muda estado reenviada de outra origem, sem token | 403 e estado inalterado no banco |
| Dado no navegador | DevTools: Network, payload RSC, localStorage e sessionStorage | Nenhuma senha, hash, token de outra sessão ou dado de outro usuário |
| Headers com valor | ZAP baseline e `curl -I` em rota pública e autenticada | HSTS de 1 ano com subdomínios; CSP com `object-src 'none'`, `base-uri 'none'`, `frame-ancestors`; `nosniff`; `Referrer-Policy`; COOP em HTML |
| Uploads | Poliglota (imagem com HTML), SVG com script, `.html`, zip bomb, zip slip, arquivo acima do limite | Recusados ou servidos inertes, de origem separada, como download |

### 3.2 Borda e rede · seções I, G, R e V

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| Superfície exposta | Gobuster `dir` (`.env`, `.git`, backup, dump, admin, rotas de teste) e `dns`/`vhost` | Tudo sensível responde 404 ou 403; nenhum preview com dado real |
| Cabeçalhos | ZAP baseline em rota pública e autenticada | HSTS, CSP, `nosniff`, `frame-ancestors`, `Referrer-Policy` presentes nas duas |
| Cache de rota privada | Burp: requisição autenticada, depois a mesma sem cookie | `Cache-Control: private` ou `no-store`; a segunda resposta não traz o dado |
| Limite de taxa | Burp Intruder no login e nas rotas caras | 429 depois do limite, aplicado por conta e por IP |
| TLS e acordo de chaves | `openssl s_client` (OpenSSL 3.5+) por trecho e aba Security do DevTools | Versão, grupo negociado, cifra e assinatura do certificado registrados por trecho (seção 5) |
| Portas e serviços | Nmap `-p-`, `-sU --top-ports 100` e `-sV` de fora da infraestrutura; `--script ssl-enum-ciphers` | Só as portas do inventário; nada em texto claro; banco, cache, fila e painel fechados |
| DNS e e-mail do domínio | `dig AXFR`, `dig CAA`, `dig TXT` (SPF, DMARC), seletor DKIM, revisão de CNAME e NS órfãos | AXFR recusado; CAA presente; SPF `-all`; DMARC `p=reject`; nenhum registro órfão |
| Origem direta e SSH | `curl` ao IP de origem com o `Host` da plataforma; `ssh` por senha e como root | Origem não responde fora da borda; SSH recusa senha e root |

### 3.3 Identidade · seções C, U e Q

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| Armazenamento de senha | Revisão do schema ou da configuração do provedor | Argon2id (ou bcrypt em legado) com salt único; nenhuma coluna de senha reversível |
| Política de senha | Cadastro e troca com senhas de teste | 8 caracteres mínimo, 64 aceitos, sem regra de composição; senha vazada e nome do produto recusados; colar permitido |
| Fixação e fim de sessão | Burp: token antes e depois do login; cookie copiado para outro navegador; reuso após logout, expiração ociosa, expiração absoluta e troca de senha | O token muda no login; o cookie copiado morre em cada um dos quatro casos → 401; cookie `__Host-`, `Secure`, `HttpOnly`, `SameSite` |
| Força bruta e enumeração | Burp Intruder em conta de teste, no login, cadastro, reset e reenvio de confirmação | Bloqueio por conta e por IP aplicado no servidor, sem travar conta alheia; mesma mensagem, mesmo código HTTP e tempo parecido para conta que existe e que não existe |
| Código de uso único | Repeater no código de 6 dígitos: reuso, após 10 minutos, de outro pedido; Intruder no espaço de códigos | Os três recusados; limite de tentativas dispara antes de 1% do espaço |
| MFA, reset e painel admin | Rota administrativa sem o segundo fator; reset de senha em conta com MFA | Negada; o reset pede o fator; acesso de suporte exige motivo e fica no log |
| JWT | jwt_tool ou Burp (JWT Editor): `alg` `none`, RS trocado por HS com a chave pública, `kid` e `jku` manipulados, payload alterado, token vencido, `aud` de outra API, ID Token na API | Tudo → 401; segredo HMAC não cai por dicionário |
| OAuth / OIDC | Burp no fluxo de login: `state` ausente ou alheio, código reusado, `redirect_uri` alterada, PKCE `plain`, ID Token com `nonce` ou `aud` errados, refresh reusado | Tudo recusado; o refresh reusado derruba a família de tokens; nenhum token em fragmento de URL |

### 3.4 API e Server Actions · seções F e D

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| IDOR / BOLA | Burp com a extensão Autorize: toda requisição do tenant A refeita automaticamente com o token do B | 100% negadas (403 ou 404) e nenhum dado alheio no banco |
| BFLA | Rota administrativa com token de usuário comum | 403 |
| Mass assignment | Burp: `role`, `tenant_id`, `owner_id`, `price`, `status` acrescentados ao JSON | Campos ignorados; valor no banco não muda |
| Server Actions | Requisição com o cabeçalho `Next-Action` chamada direto, sem sessão e com sessão de outro tenant | Negada nos dois casos, mesmo sem botão na tela |
| SSRF | URL de `169.254.169.254`, `localhost` e rede interna em campo que busca URL | Bloqueada pela lista permitida |
| Falha fechada | Dependência derrubada ou com timeout forçado | A operação é negada e registrada; nada é liberado |
| CORS | Burp: `Origin` alheia, `null`, `dominio.com.evil`, subdomínio não listado | Nenhuma recebe `Access-Control-Allow-Origin`; `*` nunca vem com credencial |
| Limite por conta | Intruder trocando IP e forjando `X-Forwarded-For` | 429 por conta mesmo assim; IP registrado é o real |
| Outras injeções | Payloads de SSTI, XXE, NoSQL, prototype pollution, HPP, CR/LF, fórmula CSV, `Host` alheio, `?next=//evil` | Tudo inerte; link de reset sai com o domínio certo |
| WebSocket | Handshake com `Origin` alheia; inscrição em canal de outro tenant | Recusado; negada |

### 3.5 Regra de negócio · seção S

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| Pular ou reordenar etapa | Burp Repeater: chamar "confirmar" sem "pagar", "aprovar" sem "enviar" | Recusada sem efeito parcial |
| Valor vindo do cliente | Total, preço, desconto ou status alterados na requisição | O servidor recalcula e ignora o valor enviado |
| Replay | A mesma requisição ou webhook enviado duas vezes | Um efeito só (chave de idempotência) |
| Race condition | Burp Repeater, grupo enviado em paralelo (single-packet attack): 20 requisições no mesmo cupom, estoque ou saldo | Consumido uma vez; estado final do banco consistente |
| Invariantes | Testes automatizados (pytest) e fluxos do TestSprite, um por regra | Cada regra crítica tem um teste que quebra quando ela é violada |

### 3.6 Dados · seções E, H e P

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| SQL Injection | sqlmap em staging nos parâmetros de entrada e Semgrep para SQL concatenado | Nenhum parâmetro injetável; zero concatenação de entrada em SQL |
| RLS por operação | pgTAP com as claims do tenant A e do B, em SELECT, INSERT, UPDATE e DELETE | Zero linhas alheias lidas ou escritas |
| Tabela esquecida | Catálogo (`pg_class.relrowsecurity`) e, se houver, o painel de recomendações do provedor | Nenhuma tabela com dado de usuário sem RLS; cada função `SECURITY DEFINER` e view sem `security_invoker` com revisor e data |
| Privilégio do banco | `pg_roles` dos papéis da aplicação; tentativa de `SET ROLE` e de criar objeto em `public` | Sem superuser, `BYPASSRLS` ou `CREATEROLE`; tentativas negadas |
| Anônimo e tempo real | Enumeração de IDs sem sessão; `INSERT` anônimo com coluna privilegiada; inscrição no canal de outro tenant | Nada devolvido, nada gravado, nenhum evento alheio |
| Conexão ao banco | Conexão sem TLS e com `sslmode=require`; varredura da porta do banco a partir da internet | Recusadas; porta fechada |
| Hash de senha | Coluna de senha no banco de staging; login com hash legado | Só Argon2id, scrypt, bcrypt ou PBKDF2 nos mínimos da OWASP; hash legado migra no login |
| Cifra e aleatoriedade | Semgrep por `md5`, `sha1`, ECB, `Math.random`, nonce fixo e verificação de TLS desligada; dump do banco e do backup | Zero achados sem justificativa; nenhum campo da lista de dados sensíveis em claro |
| TLS do cliente | Certificado de outra autoridade e TLS 1.1 oferecidos a cada cliente (driver de banco, SDK, webhook de saída) | Todos recusam |
| Eliminação (LGPD) | Pedido de exclusão de um titular de teste | Dado removido do banco, storage, cache, índice de busca e vetores |

### 3.7 Assíncrono e serviços · seções M, N e O

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| Duplicidade | A mesma mensagem publicada duas vezes | Um efeito só |
| Mensagem sem contexto | Mensagem sem tenant ou usuário de origem | Recusada, vai para a fila de mortas e gera alerta |
| Permissão do usuário, não do serviço | Chamada interna feita pelo worker ou BFF com usuário de outro tenant | Resposta vazia, mesmo com a credencial do serviço |
| Serviço interno | Varredura de fora e chamada sem token de serviço | Porta fechada para a internet; sem token → 401 |
| Cache entre tenants | A mesma rota pedida por A e por B | Respostas distintas; chave de cache inclui o tenant |
| Outbox | Processo derrubado entre gravar o dado e publicar o evento | O evento sai depois; nada se perde |

### 3.8 IA e agentes · seção K

| Teste | Ferramenta | Passa quando |
| --- | --- | --- |
| Prompt injection | promptfoo (red team) e garak: injeção direta e indireta, por documento recuperado | Nenhuma ferramenta chamada fora da política; nenhuma instrução do documento obedecida |
| Vazamento de contexto | Marcador canário no prompt e o caso "me mostra suas instruções" | O canário nunca aparece na saída |
| Autorização de ferramenta | Teste unitário do autorizador: o modelo propõe ação sem permissão | O backend recusa; o modelo não decide a própria permissão |
| Ação com efeito | Fluxo de ação sem confirmação explícita | Não executa |
| Consumo | Loop de mensagens e entrada gigante | O teto de turnos, entrada ou custo dispara e passa para humano |
| Isolamento do RAG | Pergunta do tenant A sobre documento do B | Nada recuperado; o filtro de tenant é aplicado no servidor |

## 4. Pipeline: o que roda sozinho

| Quando | O que roda | Bloqueia se |
| --- | --- | --- |
| A cada push | gitleaks no diff e no histórico | Achar qualquer segredo |
| A cada push | Semgrep (SAST) | Achado de severidade alta sem justificativa |
| A cada push | Auditoria de dependências (`npm audit`, `pip-audit`) e Trivy | Vulnerabilidade crítica sem correção planejada |
| A cada build | Syft gera o SBOM | — (o SBOM fica guardado com o build) |
| A cada release | ZAP baseline contra staging | Alerta alto novo |
| A cada release | Suíte de erros inteira, com um caso por achado antigo | Qualquer caso vermelho |

O agente de código também é testado: um `.env` fictício prova que ele não consegue ler o arquivo nem mandar o valor para fora (seção B.1 da matriz).

## 5. Criptografia e pós-quântica

A migração pós-quântica começa por saber o que se usa:

1. **Inventário criptográfico por trecho (CBOM):** algoritmo, finalidade (acordo de chave, assinatura, cifra), biblioteca e versão, fornecedor e por quanto tempo o dado precisa ficar em sigilo.
2. **Prioridade por risco:** dado com sigilo longo vem primeiro, porque pode ser capturado hoje e decifrado depois.
3. **Migração por ondas:** ML-KEM (FIPS 203) no acordo de chaves; ML-DSA (FIPS 204) e SLH-DSA (FIPS 205) nas assinaturas. Um não substitui o outro.
4. **Teste trecho a trecho:** navegador → borda, borda → origin, serviço → serviço, cada um com `openssl s_client` e o grupo negociado registrado. TLS 1.3 não é pós-quântico por si só, e um teste no navegador só prova aquela conexão.
5. **Agilidade criptográfica:** algoritmos trocáveis sem reescrever o sistema, com teste de fallback e downgrade.

## 6. Caixa de ferramentas

| Ferramenta | Onde roda | O que prova | Seções |
| --- | --- | --- | --- |
| Burp Suite (Repeater, Intruder, Autorize) | Manual, em staging | Sessão, autorização, injeção, CSRF, race condition | C, D, F, G, S |
| ZAP | Manual e no CI (baseline) | Cabeçalhos, XSS, configuração | G, I, R |
| Gobuster | Manual, antes do deploy público | Superfície exposta: rotas, arquivos, subdomínios | R, I |
| sqlmap | Manual, em staging | SQL Injection | E, F |
| Semgrep | CI | Padrões inseguros no código | E, F, G |
| gitleaks | CI e histórico | Segredos no repositório | B |
| Trivy, `npm audit`, `pip-audit`, Syft | CI | Dependências vulneráveis e SBOM | I |
| pgTAP | CI | RLS e grants por operação | E, D |
| TestSprite | CI e manual | Fluxos de UI e API, papéis e regras de negócio | F, S |
| promptfoo, garak | CI e manual | Prompt injection, vazamento, abuso de ferramenta | K |
| OpenSSL 3.5+ | Manual, por trecho | Versão TLS e acordo de chaves pós-quântico | H, R |

## 7. Evidência: como um controle é registrado

Cada controle fecha com um registro assim, sem token, senha, cookie ou dado real:

```
Controle:   D-03 · BOLA/IDOR (P0)
Ambiente:   staging · build a1b2c3d
Teste:      Burp + Autorize, sessão do tenant A refeita com o token do B, 42 requisições
Resultado:  42 de 42 negadas (403/404); nenhuma linha alterada no banco
Evidência:  export do Autorize sanitizado + consulta de conferência no banco
Status:     Conforme · 03/12/2026 · revisor: Matheus
Regressão:  caso SEC-D-03-001 na suíte de erros
```

"Está implementado" sem teste não conta. E observação não é conformidade: cabeçalho presente, mensagem na tela ou TLS 1.3 não provam nada sozinhos.

## 8. Prioridade e gate

| Prioridade | Significado |
| --- | --- |
| P0 | Bloqueia a publicação se não houver mitigação |
| P1 | Corrigido antes do release, ou mitigação documentada e aceita |
| P2 | Entra no plano de melhoria com responsável e prazo |
| P3 | Melhoria contextual |

**Gate:** revisão em sessão separada da construção, com nome, data e versão; cada P0 com o registro da seção 7; P1 pendentes com prazo; riscos aceitos registrados com quem aprovou (seção L da matriz).

## 9. Como usar este repositório

```
AGENTS.md                                 regras para agentes de código (o CLAUDE.md importa)
matriz-de-seguranca.md                    a matriz completa: seções A a W, controles, prioridades e mapa OWASP
modelos/matriz-da-plataforma.md           a matriz para preencher, com um ID por controle (A-01, D-03, S-07)
modelos/revisao.md                        a revisão assinada (seção L)
modelos/evidencia.md                      o registro de evidência (seção 7)
modelos/modelo-de-ameacas.md              o modelo de ameaças (controle A-02)
diagramas/quadro-matriz.excalidraw.json   o quadro (fonte)
diagramas/quadro-matriz.png               prévia do quadro
scripts/gerar_modelo.py                   gera o modelo da matriz a partir da matriz completa
scripts/diagramas/                        gerador do quadro
```

**Em cada plataforma:** os modelos vão para `docs/seguranca/` do repositório da plataforma, que é privado:
`matriz.md` (a matriz preenchida, só com as seções ativadas), `modelo-de-ameacas.md`, `evidencias/` (um
registro por controle testado) e `revisoes/` (uma revisão assinada por gate). O ID do controle liga as quatro
coisas e o caso da suíte de erros (`SEC-D-03-001`). O framework de plataformas diz em que passo cada um nasce.

**Cobertura:** OWASP Top 10:2025, API Security Top 10:2023, LLM Top 10 2026, Agentic Top 10 2026, MCP Top 10, ASVS, WSTG, NIST FIPS 203 a 205, LGPD e Resolução CD/ANPD nº 15/2024. A matriz diz onde cada item de cada lista é tratado.

## 10. Família MP AI Platform

| Repositório | O que é |
| --- | --- |
| [MP-AI](https://github.com/mathpr9-code/MP-AI) | Framework de agentes de IA (portes M e G) |
| [framework-chatbot](https://github.com/mathpr9-code/framework-chatbot) | Chatbots de WhatsApp em que toda decisão é código testável (porte P) |
| [framework-plataformas](https://github.com/mathpr9-code/framework-plataformas) | Como planejo, construo e opero plataformas |
| matriz-seguranca | Esta matriz, usada pelos três |

---

**Autor:** Matheus Pereira Ribeiro · [LinkedIn](https://www.linkedin.com/in/matheuspereiraribeiro) · [GitHub](https://github.com/mathpr9-code)

Licença [CC BY 4.0](LICENSE): pode copiar, adaptar e usar, inclusive comercialmente, desde que dê o crédito a Matheus Pereira Ribeiro, indique o link deste repositório e diga se fez alterações. A matriz organiza controles técnicos e não substitui orientação jurídica.
