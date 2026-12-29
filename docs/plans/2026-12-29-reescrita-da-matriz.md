# Plano: reescrita da Matriz de Segurança (29/12/2026)

Executa a decisão `docs/decisoes/2026-12-29-reescrita-da-matriz.md`. Base: `docs/mapa-cobertura-asvs-wstg.md`. Nível-alvo: ASVS 5.0 L1 e L2 completos; L3 onde marcado.

## Regras de execução

- Controle novo entra no fim da tabela da seção. Nenhum ID existente muda.
- Toda linha nova tem: controle, critério verificável, evidência, prioridade e referência (ASVS, WSTG ou outra fonte oficial).
- Linha parcial é reescrita no lugar, com o critério que faltava.
- Cada etapa termina com `python scripts/gerar_modelo.py`, quadro regenerado, README e Notion atualizados no mesmo dia, um commit por etapa.
- Nada de plataforma real, cliente ou achado entra aqui.

## Etapa 1 — Autenticação, senha e sessão (seção C)

A seção com mais lacunas: 37 de 47 requisitos de autenticação e 11 de 19 de sessão em falta.

Reescrever no lugar: Login e recuperação; MFA (quando é obrigatório: administrador e operação privilegiada, P0); Cookies (valores exigidos: `Secure`, `HttpOnly`, `SameSite`, prefixo `__Host-`); Ciclo de sessão (tempo ocioso e absoluto definidos e documentados, por perfil); Proteção de tentativas (limites no servidor, por conta e por IP, sem permitir bloqueio malicioso de conta alheia; enumeração coberta em login, cadastro e reset, inclusive por tempo de resposta); Reautenticação (P1, com a lista de operações que a exigem).

Controles novos (ASVS V6, V7, V11.5):

- Política de senha: mínimo de tamanho, sem regra de composição, até 64 caracteres aceitos, sem troca periódica, verificada como recebida, colar permitido.
- Senha vazada e lista de contexto: conferida contra base de senhas vazadas e contra palavras do próprio produto.
- Troca de senha exige a atual; troca de e-mail ou telefone exige reautenticação e avisa o endereço antigo.
- Reset não contorna o MFA; administrador inicia o reset mas não escolhe a senha; sem pergunta secreta.
- Código de uso único: fonte segura, vale uma vez, prazo (10 minutos fora de banda), preso ao pedido, rate limit, guardado com hash.
- SMS como fator só com telefone validado e alternativa mais forte oferecida; e-mail não é fator.
- Aviso ao usuário de tentativa suspeita e de mudança de credencial.
- Sem conta padrão; todos os caminhos de autenticação documentados com a mesma força.
- Verificação de e-mail no cadastro.
- Token de sessão com 128 bits de fonte segura; sessão só nasce com ação do usuário.
- Encerrar as outras sessões após troca de senha ou de fator; usuário vê e encerra as próprias sessões; administrador encerra sessões de qualquer usuário; sessões encerradas quando a conta é desativada.
- Número de sessões simultâneas definido.
- Dado sensível nunca em URL nem query string.
- Comparação de segredo em tempo constante.

Testes (seção R): fixação de sessão, sequestro com cookie copiado, sessões simultâneas, canal alternativo mais fraco, MFA, passkeys.

## Etapa 2 — Seção nova U. Tokens, OAuth e identidade federada

Nenhum requisito coberto hoje (ASVS V9 e V10; WSTG JWT, OAuth, OIDC).

- JWT: assinatura validada antes de ler o conteúdo; lista fechada de algoritmos, `none` recusado; chave só de fonte pré-configurada; `exp` e `nbf` conferidos; tipo e finalidade conferidos; `aud` conferido; expiração curta; nada sensível no payload; rotação da chave de assinatura.
- Refresh token: fora do navegador, expiração absoluta, rotação com detecção de reuso, revogável.
- Login com provedor externo (cliente): PKCE e `state`; `nonce` do ID Token; `aud` igual ao `client_id`; usuário identificado por `iss` + `sub`, nunca por e-mail; `redirect_uri` exato; só os escopos necessários; metadados do provedor conferidos; identidade não forjável por outro provedor com o mesmo identificador; força e recência da autenticação conferidas.
- API como servidor de recursos: só aceita token destinado a ela; decisão baseada nas claims; token preso ao remetente (mTLS ou DPoP) em L3.
- Provedor de identidade: os requisitos do servidor de autorização (ASVS V10.4, V10.6, V10.7) ficam como "exigência do provedor": conferir na configuração e registrar; não se aplica quando a plataforma não é o provedor.

## Etapa 3 — APIs, entradas, injeções e arquivos (seções F e G)

Reescrever no lugar: CORS (lista fechada de origens, origem refletida proibida, `*` nunca com credencial, regra válida para toda função e rota); Rate limit (tabela por endpoint, limite por conta além de IP, cabeçalho de intermediário não forjável, P0 em autenticação); Validação de entrada (profundidade de JSON, Unicode, ReDoS, operadores de filtro da camada de dados); Erros (erro do banco, stack trace, modo debug, resposta que enumera usuário); Uploads (conteúdo real do arquivo, não só extensão; SVG e HTML; nome definido pelo servidor; cota por usuário; compactado com limite de tamanho descompactado, número de arquivos, sem symlink e sem zip slip; nunca executado no servidor; servido de domínio separado; antivírus quando a origem não é confiável); CSRF (mecanismo: `SameSite`, conferência de Origin, token; CSRF de login); Security headers (valores exigidos: HSTS 1 ano com subdomínios, CSP com `object-src 'none'`, `base-uri 'none'`, nonce, `frame-ancestors`, endereço de relatório; COOP; checagem automática no pipeline); XSS (codificação por contexto, decodificação única, `textContent`, sanitização de HTML rico, Markdown e SVG).

Controles novos (ASVS V1, V3, V4, V5, V15.3; WSTG Injeção e Lado do cliente):

- Redirecionamento aberto: destino externo só em lista permitida; aviso ao sair.
- Cabeçalho Host não compõe link nem URL absoluta.
- Injeções sem controle hoje: template no servidor, XXE, NoSQL, prototype pollution, poluição de parâmetro HTTP, SMTP/IMAP, CSV na exportação, request smuggling, divisão de resposta, log injection, URL com `javascript:` e `data:`.
- Resposta de API ou arquivo nunca renderiza como página (`Content-Type` com charset, `nosniff`, `Content-Disposition`, `Sec-Fetch-*`).
- Ação sensível só por método não seguro; requisição que não dispara preflight não chama função sensível; só métodos HTTP usados são aceitos; TRACE desligado.
- WebSocket e tempo real: WSS, Origin conferido no handshake, token obtido pela sessão autenticada, autorização por canal.
- postMessage confere origem; JSONP desligado; dado autenticado fora de script; SRI e inventário de recursos externos.
- Aplicações distintas em hostnames distintos.
- Abuso de envio: formulário que dispara e-mail ou SMS tem limite por conta e custo monitorado.
- Comparação estrita de tipo; parsers diferentes lendo o mesmo dado do mesmo jeito.
- `Clear-Site-Data` no logout; `Cache-Control: no-store` em dado sensível; dado sensível não vai para rastreador de terceiro; metadado de arquivo enviado removido.
- Modo debug, listagem de diretório, documentação interna, endpoint de monitoramento e versão de componente não expostos.

Testes (seção R): CORS, rate limit e seu contorno, cada injeção acima, WebSocket, cache poisoning e cache deception, tomada de subdomínio, métodos HTTP, confusão de caminho, webhooks de entrada, GraphQL e JSON-RPC/MCP quando houver.

## Etapa 4 — Banco de dados (seção E, Postgres genérico)

Renomear para "Banco de dados (Postgres)". Regras de provedor viram notas.

Reescrever no lugar: RLS habilitada (teste por tabela no pipeline; tabela sem RLS barra o deploy; RLS forçada também para o dono); RPC, views e funções (`SECURITY DEFINER` com `search_path` fixo e revisão nominal; views com `security_invoker`); Storage (bucket privado por padrão; teste de acesso anônimo a cada bucket).

Controles novos: conexão só com TLS verificado; regras de quem conecta de onde; permissões do schema `public` revogadas; extensões inventariadas; auditoria de comandos DDL e de acesso privilegiado; política anônima nunca filtra só por status (exige segredo ou identidade); canal de tempo real segue RLS; papel padrão quando falta registro é o mínimo, nunca um papel operacional; migrações reproduzem o banco do zero em ambiente limpo.

## Etapa 5 — Criptografia e comunicação (seção H)

Reescrever no lugar: Hash de senha (unificar C e H: Argon2id com parâmetros mínimos da OWASP, conferidos na fonte na hora; verificação só no servidor; senhas secundárias, como link compartilhado, seguem a mesma regra; migração de hash antigo; nunca SHA-256 sem sal nem conferência no navegador); Dados sensíveis (lista de campos que exigem cifra de aplicação; chave no cofre; teste: dump do banco não revela o campo); TLS em trânsito (versões 1.2 e 1.3 exigidas, cipher suites recomendadas, cliente valida certificado do servidor, inclusive o do banco).

Controles novos: mínimo de 128 bits de segurança; cifra autenticada (AES-GCM), sem ECB nem padding fraco, nonce nunca reutilizado; só hash aprovado, MD5 e SHA-1 proibidos; valor não adivinhável de fonte segura com 128 bits, IDs públicos não sequenciais; derivação de chave de senha com função aprovada; falha criptográfica sem vazar informação; revogação de certificado; certificado interno confiável ou fixado.

## Etapa 6 — Logs, monitoramento e erros (seção J)

Reescrever no lugar: Logs de segurança (catálogo de eventos: autenticação, autorização negada, mudança de papel, ação administrativa, tentativa de contornar controle, erro inesperado, falha de controle); Alertas (regra de alerta por classe de ataque da seção R; tempo de detecção medido).

Controles novos: inventário de logs (evento, formato, destino, acesso, retenção); metadados mínimos em todo registro (quando, onde, quem, o quê, correlação); relógios sincronizados e hora em UTC; log enviado a sistema separado; log injection; tratador de último recurso para exceção não tratada; iscas (credencial e registro falsos que alertam ao serem tocados); regra "ataque sem alerta reprova": todo teste da seção R indica qual alerta de J deve disparar.

## Etapa 7 — Seção nova V. Redes e protocolos

- Inventário de portas e serviços expostos, conferido com varredura (Nmap ou equivalente) contra o esperado, a cada mudança de infraestrutura.
- Protocolos sem cifra proibidos: Telnet, FTP, POP3, IMAP e SMTP em claro, SNMP v1 e v2, HTTP sem redirecionamento.
- SSH: só por chave, sem root, porta e origem restritas, sem senha.
- Banco, cache, fila e painel sem porta pública.
- DNS: transferência de zona fechada, subdomínio órfão (takeover), CAA, DNSSEC quando o registrador permitir.
- E-mail do domínio: SPF, DKIM e DMARC com política de rejeição.
- IP de origem escondido atrás da borda; teste confirma que a origem não responde direto.
- NTP: relógio sincronizado em todos os componentes.
- Rede interna: segmentação, serviços internos sem rota pública, regras de firewall versionadas.
- SMB, RDP, LDAP, Kerberos, DHCP: aplicam-se só com rede corporativa ou servidor próprio; em plataforma em nuvem, registrar "não se aplica, com motivo".

Testes: varredura de portas, versão de serviço, TLS por serviço, transferência de zona, SPF/DKIM/DMARC, origem direta.

## Etapa 8 — Seção nova W. Pessoas, contas e continuidade

- Engenharia social: recuperação de conta pelo suporte com prova de identidade; phishing de administrador (MFA resistente a phishing, passkey ou chave física); domínio parecido monitorado.
- Máquina do desenvolvedor: disco cifrado, bloqueio de tela, MFA na conta do repositório, proteção de branch e revisão obrigatória, extensões de navegador e de editor revisadas.
- Ponto único de falha: domínio com trava e renovação automática; recuperação testada das contas críticas (e-mail, registrador, cofre, provedor); segunda pessoa ou procedimento lacrado para time de uma pessoa.
- Fornecedor: o que fazer quando o provedor é invadido ou sai do ar; exportação dos dados testada.
- Pagamento: dado de cartão nunca passa pelo servidor da plataforma.
- Canal de reporte de falha: `security.txt` e endereço monitorado.
- Saída de cliente: eliminação dos dados do tenant no fim do contrato, com evidência.
- Consentimento de cookies e rastreadores.
- Dependência sugerida por IA: pacote inexistente ou malicioso barrado antes de entrar (revisão de origem obrigatória).
- Guarda de registros de acesso: só depois de confirmar a obrigação na fonte oficial (pendência).

## Etapa 9 — Seções A, D, I, O, P, Q, S e T

Ajustes menores, cada um com referência:

- A: necessidades de comunicação e serviços externos documentados; componentes de risco e funcionalidade perigosa destacados.
- D: regras por campo documentadas; mudança de permissão vale na hora, com mitigação quando o token autocontido atrasa; atributos de contexto usados na decisão documentados; teste automático de todo endpoint por papel.
- I: prazo de correção de componente vulnerável por risco; dependência vem do repositório esperado; certificado publicamente confiável; sem credencial padrão em serviço; anti-robô sobe para P1 em cadastro, login e fluxos abusáveis.
- O: cache guarda só resposta do tipo esperado; custo de consulta cara limitado.
- S: aprovação por mais de uma pessoa em fluxo de alto valor; tempo humano realista entre etapas.
- T: frentes novas: tokens e OAuth, redes, pessoas e continuidade, monitoramento.
- Mapa de cobertura (início da Matriz): acrescentar coluna ASVS 5.0 por seção.

## Etapa 10 — Fechamento

- Não se aplica: seção curta listando os 51 candidatos com o motivo, para que a omissão seja decisão e não esquecimento.
- `python scripts/gerar_modelo.py`; quadro; README; nota de revisão datada no fim da Matriz; Notion no mesmo dia; `docs/historico.md`.
- Conferência final: reler o mapa de cobertura e marcar cada "Falta" e "Parcial" como resolvido ou justificado.

## O que não entra neste plano

- Laboratório no Kali: plano próprio, depois desta reescrita; os roteiros de ataque da seção R são o seu roteiro.
- Regeneração das plataformas próprias: planos nos repositórios de cada plataforma.
- Plataforma de monitoramento: projeto à parte.
