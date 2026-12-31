# Mapa de cobertura da Matriz de Segurança contra o OWASP ASVS 5.0 e o WSTG

Data: 29/12/2026, com conferência final em 31/12/2026 (seção 8). As seções 1 a 7 descrevem a Matriz no commit `9681127`, antes da reescrita; a seção 8 registra o estado depois dela.

## 1. Como ler

- Cada um dos 345 requisitos do ASVS 5.0.0 foi comparado com o texto da Matriz e recebeu uma situação:
  - **Coberto:** a Matriz tem controle que exige o mesmo.
  - **Parcial:** a Matriz toca no assunto, mas sem critério verificável (valor, regra ou teste).
  - **Falta:** não há controle.
  - **Não se aplica:** candidato a "não se aplica, com motivo". A decisão final é do dono da Matriz.
- A classificação é uma leitura do texto, feita uma vez. Linha marcada como Coberto ou Parcial merece conferência na reescrita.
- O ASVS trata só da aplicação. A Matriz já cobre temas que ele não tem (agentes de desenvolvimento, IA, filas, LGPD, acesso privilegiado, lógica de negócio). Esses não aparecem como lacuna nem como mérito neste mapa.
- O ASVS tem três níveis. L1 é o mínimo, L2 é o indicado para a maioria das aplicações que tratam dado sensível, L3 é para sistemas críticos.

## 2. Resumo por capítulo do ASVS

| Capítulo | Requisitos | Coberto | Parcial | Falta | Não se aplica |
| --- | ---: | ---: | ---: | ---: | ---: |
| V1 Codificação e sanitização | 30 | 4 | 7 | 10 | 9 |
| V2 Validação e lógica de negócio | 13 | 7 | 3 | 3 | 0 |
| V3 Segurança do frontend web | 31 | 2 | 9 | 19 | 1 |
| V4 API e serviços web | 16 | 0 | 3 | 13 | 0 |
| V5 Arquivos | 13 | 2 | 3 | 8 | 0 |
| V6 Autenticação | 47 | 0 | 5 | 37 | 5 |
| V7 Sessão | 19 | 2 | 6 | 11 | 0 |
| V8 Autorização | 13 | 7 | 3 | 3 | 0 |
| V9 Tokens autocontidos (JWT) | 7 | 0 | 0 | 7 | 0 |
| V10 OAuth e OIDC | 36 | 0 | 0 | 15 | 21 |
| V11 Criptografia | 24 | 5 | 6 | 12 | 1 |
| V12 Comunicação segura | 12 | 3 | 5 | 4 | 0 |
| V13 Configuração | 21 | 7 | 7 | 7 | 0 |
| V14 Proteção de dados | 13 | 5 | 5 | 3 | 0 |
| V15 Código e arquitetura seguros | 21 | 5 | 7 | 7 | 2 |
| V16 Logs e tratamento de erro | 17 | 7 | 2 | 8 | 0 |
| V17 WebRTC | 12 | 0 | 0 | 0 | 12 |
| **Total** | **345** | **56** | **71** | **167** | **51** |

Por nível do ASVS:

| Nível | Requisitos | Coberto | Parcial | Falta | Não se aplica |
| --- | ---: | ---: | ---: | ---: | ---: |
| L1 | 70 | 16 | 24 | 25 | 5 |
| L2 | 183 | 32 | 31 | 91 | 29 |
| L3 | 92 | 8 | 16 | 51 | 17 |

## 3. Onde as lacunas se concentram

1. **Autenticação (V6): 37 de 47 em falta.** A Matriz trata bem o hash da senha e deixa o resto para "o provedor cuida". Faltam política de senha, ciclo de vida da conta, códigos de uso único, recuperação e regras de MFA.
2. **Tokens e OAuth (V9 e V10): nenhum requisito coberto.** Validação de JWT (assinatura, algoritmo, expiração, audiência) e o fluxo de login com provedor externo (PKCE, state, nonce) não têm controle.
3. **Sessão (V7): 11 de 19 em falta.** Não há tempo ocioso nem tempo máximo, nem encerramento das outras sessões após troca de senha.
4. **Frontend (V3): 19 de 31 em falta.** Cookies e cabeçalhos existem como linha única, sem valores. Faltam prefixo de cookie, diretivas mínimas da CSP, redirecionamento externo, postMessage e recursos de terceiros.
5. **API (V4): nada coberto por inteiro.** Faltam cabeçalhos de intermediário forjáveis, request smuggling, WebSocket e métodos HTTP.
6. **Arquivos (V5): 8 de 13 em falta.** Upload é uma linha; faltam conteúdo real, compactados, cota, antivírus e execução no servidor.
7. **Logs (V16): 8 de 17 em falta.** Faltam inventário de logs, relógio sincronizado, registro de tentativa de contorno e envio a sistema separado.

No nível L1, o mínimo do ASVS, a Matriz cobre 16 de 70 por inteiro e deixa 25 sem controle.

## 4. Cruzamento com o WSTG (testes)

Comparação dos casos de teste do WSTG com as seções R e T da Matriz.

| Categoria do WSTG | A Matriz já testa | Sem teste previsto |
| --- | --- | --- |
| Levantamento de informação | Superfície exposta (diretórios, subdomínios) | Busca em mecanismos de pesquisa, identificação de servidor e framework, arquivos de metadados |
| Configuração e publicação | HSTS, CSP, painéis administrativos, backups e arquivos soltos | Métodos HTTP, tomada de subdomínio, armazenamento em nuvem, confusão de caminho, contorno de feature flag, envenenamento de cache |
| Gestão de identidade | Enumeração de conta (parcial), papéis | Processo de cadastro, provisionamento de conta, verificação de e-mail |
| Autenticação | Bloqueio por tentativas, reset, "lembrar-me" (parciais) | Credencial padrão, contorno do esquema, canal alternativo mais fraco, MFA, passkeys, OpenID Connect |
| Autorização | IDOR, escalada de privilégio, contorno, isolamento de tenant | Fraquezas de OAuth (cliente e servidor), travessia de diretório |
| Sessão | Atributos de cookie, logout, expiração, CSRF | Fixação de sessão, JWT, sessões simultâneas, sequestro, variáveis de sessão expostas |
| Injeção | SQL, comando, mass assignment, SSRF, desserialização | NoSQL, template no servidor, XML, prototype pollution, cabeçalho Host, request smuggling, poluição de parâmetro, divisão de resposta, SMTP/IMAP, ReDoS, normalização Unicode, CSV, redirecionamento no servidor, diferença entre parsers JSON |
| Tratamento de erro | Mensagem genérica e logs (T-16) | — |
| Criptografia | TLS por trecho, primitivas (seção H) | Padding oracle |
| Lógica de negócio | Salto de etapa, replay, concorrência, limites, valores forjados | Upload de arquivo malicioso, funcionalidade de pagamento, negação de estoque |
| Lado do cliente | XSS, armazenamento do navegador, clickjacking (via cabeçalhos) | Teste de CORS, redirecionamento no cliente, WebSocket, postMessage, XSSI, tabnabbing, DOM clobbering, vazamento entre origens, service workers, injeção de HTML e CSS |
| API | Autorização por objeto e por função, exposição excessiva, mass assignment | Teste de rate limit e consumo, webhooks de entrada, GraphQL, JSON-RPC e MCP, reconhecimento de API |

Dois pontos de atenção: CORS e rate limit existem como controle nas seções F e I, mas a seção R não tem teste para nenhum dos dois.

## 5. O que fica fora do ASVS e também falta na Matriz

O ASVS não trata de infraestrutura, pessoas nem operação. Estes temas vêm do levantamento feito nesta revisão:

- **Redes e protocolos:** inventário de portas, protocolos sem cifra proibidos, SSH, DNS, e-mail (SPF, DKIM, DMARC), banco sem porta pública, origem escondida atrás da borda, sincronização de relógio.
- **Postgres genérico:** conexão com TLS verificado, regras de conexão, `search_path` em função privilegiada, permissões do schema público, RLS forçada, extensões, auditoria. Hoje a seção E é escrita para um provedor.
- **Anti-robô:** hoje é uma linha P2 na seção I.
- **Engenharia social:** recuperação de conta pelo suporte, phishing de administrador, domínio parecido.
- **Máquina e contas do desenvolvedor:** disco cifrado, MFA no repositório, proteção de branch.
- **Ponto único de falha:** domínio, e-mail de recuperação, registrador e cofre.
- **Pagamento:** dado de cartão fora do servidor da plataforma.
- **Canal de reporte de falha**, **incidente em fornecedor**, **saída de cliente** (eliminação dos dados do tenant) e **consentimento de cookies**.
- **Guarda de registros de acesso:** obrigação legal a confirmar na fonte oficial antes de virar controle.
- **Monitoramento:** cada teste da seção R precisa ter um alerta correspondente na seção J.

## 6. Requisito a requisito

Identificadores do ASVS 5.0.0. A coluna "O que falta" está em branco quando o requisito está coberto.


### V1 Codificação e sanitização

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 1.1.1 | L2 | Falta | — | Decodificar a entrada uma única vez, antes de validar |
| 1.1.2 | L2 | Parcial | G | Codificação de saída só aparece como "XSS", sem regra de onde é feita |
| 1.2.1 | L1 | Parcial | G | Codificação por contexto (HTML, atributo, CSS, cabeçalho) |
| 1.2.2 | L1 | Falta | — | URL montada com dado externo: codificar e bloquear javascript: e data: |
| 1.2.3 | L1 | Parcial | G | Codificação ao montar JavaScript e JSON |
| 1.2.4 | L1 | Coberto | E, F |  |
| 1.2.5 | L1 | Coberto | F |  |
| 1.2.6 | L2 | Não se aplica | — | Sem LDAP |
| 1.2.7 | L2 | Não se aplica | — | Sem XPath |
| 1.2.8 | L2 | Não se aplica | — | Sem LaTeX |
| 1.2.9 | L2 | Falta | — | Escapar caracteres especiais em expressão regular montada com entrada |
| 1.2.10 | L3 | Parcial | O | Fórmula de planilha tratada só na importação; falta na exportação CSV |
| 1.3.1 | L1 | Parcial | G | Sanitização de HTML de editor rico com biblioteca conhecida |
| 1.3.2 | L1 | Parcial | K | Proibição de eval só aparece para código gerado por IA |
| 1.3.3 | L2 | Parcial | F | Sanitização por contexto perigoso |
| 1.3.4 | L2 | Falta | — | SVG enviado por usuário sem script nem foreignObject |
| 1.3.5 | L2 | Falta | — | Markdown, CSS e linguagens de template enviados por usuário |
| 1.3.6 | L2 | Coberto | F |  |
| 1.3.7 | L2 | Falta | — | Injeção de template no servidor |
| 1.3.8 | L2 | Não se aplica | — | Sem JNDI |
| 1.3.9 | L2 | Não se aplica | — | Sem memcache |
| 1.3.10 | L2 | Não se aplica | — | Sem format string |
| 1.3.11 | L2 | Falta | — | Injeção em SMTP/IMAP (cabeçalho de e-mail) |
| 1.3.12 | L3 | Falta | — | Expressão regular sem retrocesso exponencial (ReDoS) |
| 1.4.1 | L2 | Não se aplica | — | Linguagem com memória gerenciada |
| 1.4.2 | L2 | Não se aplica | — | Linguagem com memória gerenciada |
| 1.4.3 | L2 | Não se aplica | — | Linguagem com memória gerenciada |
| 1.5.1 | L1 | Falta | — | Parser XML sem entidade externa (XXE) |
| 1.5.2 | L2 | Coberto | F |  |
| 1.5.3 | L3 | Falta | — | Parsers diferentes lendo o mesmo dado do mesmo jeito |

### V2 Validação e lógica de negócio

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 2.1.1 | L1 | Parcial | F | Regras de validação documentadas por campo |
| 2.1.2 | L2 | Falta | — | Coerência entre campos combinados documentada |
| 2.1.3 | L2 | Coberto | S |  |
| 2.2.1 | L1 | Coberto | F |  |
| 2.2.2 | L1 | Coberto | F, S |  |
| 2.2.3 | L2 | Falta | — | Combinação de campos validada (ex.: CEP x cidade) |
| 2.3.1 | L1 | Coberto | S |  |
| 2.3.2 | L2 | Coberto | S |  |
| 2.3.3 | L2 | Coberto | S |  |
| 2.3.4 | L2 | Coberto | S |  |
| 2.3.5 | L3 | Parcial | S | Aprovação por mais de uma pessoa em fluxo de alto valor (hoje só exemplo) |
| 2.4.1 | L2 | Parcial | F, I | Anti-automação existe como linha genérica; proteção contra robô é P2 |
| 2.4.2 | L3 | Falta | — | Tempo humano realista entre etapas do fluxo |

### V3 Segurança do frontend web

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 3.1.1 | L3 | Falta | — | Recursos de segurança exigidos do navegador documentados |
| 3.2.1 | L1 | Falta | — | Resposta de API ou arquivo não renderiza como página (Sec-Fetch, CSP sandbox, Content-Disposition) |
| 3.2.2 | L1 | Parcial | G | Texto exibido com função segura (textContent) |
| 3.2.3 | L3 | Falta | — | DOM clobbering |
| 3.3.1 | L1 | Parcial | C | Secure existe; falta prefixo __Host- ou __Secure- |
| 3.3.2 | L2 | Parcial | C | SameSite "conforme fluxo", sem valor exigido |
| 3.3.3 | L2 | Falta | — | Prefixo __Host- no cookie |
| 3.3.4 | L2 | Parcial | C | HttpOnly existe; falta "token só trafega por Set-Cookie" |
| 3.3.5 | L3 | Falta | — | Tamanho máximo do cookie |
| 3.4.1 | L1 | Parcial | G | HSTS sem valor mínimo (1 ano, subdomínios) |
| 3.4.2 | L1 | Parcial | F | CORS sem lista fechada de origens nem regra para * com credencial |
| 3.4.3 | L2 | Parcial | G | CSP sem diretivas mínimas (object-src, base-uri, nonce) |
| 3.4.4 | L2 | Coberto | G |  |
| 3.4.5 | L2 | Coberto | G |  |
| 3.4.6 | L2 | Parcial | G | "Frame protection" sem exigir frame-ancestors |
| 3.4.7 | L3 | Falta | — | CSP com endereço de relatório de violação |
| 3.4.8 | L3 | Falta | — | Cross-Origin-Opener-Policy |
| 3.5.1 | L1 | Parcial | G | CSRF em uma linha, sem mecanismo |
| 3.5.2 | L1 | Falta | — | Requisição que não dispara preflight não chama função sensível |
| 3.5.3 | L1 | Falta | — | Ação sensível só por POST/PUT/PATCH/DELETE |
| 3.5.4 | L2 | Falta | — | Aplicações diferentes em hostnames diferentes |
| 3.5.5 | L2 | Falta | — | postMessage confere a origem |
| 3.5.6 | L3 | Falta | — | JSONP desligado |
| 3.5.7 | L3 | Falta | — | Dado autenticado fora de arquivo de script (XSSI) |
| 3.5.8 | L3 | Falta | — | Recurso autenticado não carrega por chamada de outra origem |
| 3.6.1 | L3 | Falta | — | Recurso externo com versão fixa e SRI |
| 3.7.1 | L2 | Não se aplica | — | Sem tecnologia de cliente obsoleta |
| 3.7.2 | L2 | Falta | — | Redirecionamento externo só para destino em lista permitida |
| 3.7.3 | L3 | Falta | — | Aviso ao sair para URL externa |
| 3.7.4 | L3 | Falta | — | Domínio na lista de preload do HSTS |
| 3.7.5 | L3 | Falta | — | Comportamento quando o navegador não suporta os recursos exigidos |

### V4 API e serviços web

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 4.1.1 | L1 | Falta | — | Content-Type correto e com charset em toda resposta |
| 4.1.2 | L2 | Falta | — | API não redireciona HTTP para HTTPS de forma transparente |
| 4.1.3 | L2 | Falta | — | Cabeçalho de intermediário (X-Forwarded-*) não pode ser forjado pelo usuário |
| 4.1.4 | L3 | Falta | — | Só métodos HTTP usados são aceitos |
| 4.1.5 | L3 | Parcial | H | Assinatura por mensagem citada para webhooks e artefatos |
| 4.2.1 | L2 | Falta | — | HTTP request smuggling |
| 4.2.2 | L3 | Falta | — | Content-Length coerente |
| 4.2.3 | L3 | Falta | — | HTTP/2 e HTTP/3 sem cabeçalho de conexão |
| 4.2.4 | L3 | Falta | — | Cabeçalho sem CR/LF |
| 4.2.5 | L3 | Falta | — | URI e cabeçalho dentro do tamanho aceito |
| 4.3.1 | L2 | Parcial | O | Limite de consulta cara na camada de dados (hoje só paginação) |
| 4.3.2 | L2 | Falta | — | Introspecção GraphQL desligada em produção (vale se a extensão GraphQL do banco estiver ativa) |
| 4.4.1 | L1 | Parcial | G | TLS exigido, sem citar WebSocket |
| 4.4.2 | L2 | Falta | — | WebSocket confere Origin no handshake |
| 4.4.3 | L2 | Falta | — | Token próprio de WebSocket segue as regras de sessão |
| 4.4.4 | L2 | Falta | — | Token de WebSocket obtido pela sessão HTTPS autenticada |

### V5 Arquivos

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 5.1.1 | L2 | Parcial | G | Tipos, extensões e tamanho por funcionalidade de upload documentados |
| 5.2.1 | L1 | Coberto | G, F |  |
| 5.2.2 | L1 | Parcial | G | Extensão conferida; falta conferir o conteúdo real do arquivo |
| 5.2.3 | L2 | Falta | — | Tamanho descompactado e número de arquivos de um compactado |
| 5.2.4 | L3 | Falta | — | Cota de arquivos por usuário |
| 5.2.5 | L3 | Falta | — | Compactado com symlink recusado |
| 5.2.6 | L3 | Falta | — | Limite de pixels de imagem |
| 5.3.1 | L1 | Falta | — | Arquivo enviado nunca é executado no servidor |
| 5.3.2 | L1 | Coberto | F |  |
| 5.3.3 | L3 | Falta | — | Descompactação ignora caminho informado (zip slip) |
| 5.4.1 | L2 | Parcial | G | Nome de arquivo no download definido pelo servidor |
| 5.4.2 | L2 | Falta | — | Nome de arquivo servido codificado |
| 5.4.3 | L2 | Falta | — | Antivírus em arquivo de origem não confiável |

### V6 Autenticação

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 6.1.1 | L1 | Parcial | C | Rate limit e anti-automação citados; falta documentar e evitar bloqueio malicioso de conta |
| 6.1.2 | L2 | Falta | — | Lista de palavras do contexto proibidas em senha |
| 6.1.3 | L2 | Falta | — | Todos os caminhos de autenticação documentados com a mesma força |
| 6.2.1 | L1 | Falta | — | Tamanho mínimo de senha |
| 6.2.2 | L1 | Parcial | C | Troca de senha citada em "login e recuperação" |
| 6.2.3 | L1 | Falta | — | Troca de senha exige a senha atual |
| 6.2.4 | L1 | Falta | — | Senha conferida contra lista das mais comuns |
| 6.2.5 | L1 | Falta | — | Sem regra de composição de caracteres |
| 6.2.6 | L1 | Falta | — | Campo de senha mascarado |
| 6.2.7 | L1 | Falta | — | Colar e gerenciador de senha permitidos |
| 6.2.8 | L1 | Falta | — | Senha verificada como recebida, sem truncar |
| 6.2.9 | L2 | Falta | — | Senha de 64 caracteres ou mais aceita |
| 6.2.10 | L2 | Falta | — | Sem troca periódica obrigatória |
| 6.2.11 | L2 | Falta | — | Lista de palavras do contexto aplicada |
| 6.2.12 | L2 | Falta | — | Senha conferida contra base de senhas vazadas |
| 6.3.1 | L1 | Parcial | C | Credential stuffing e força bruta em uma linha P1 |
| 6.3.2 | L1 | Falta | — | Sem conta padrão (admin, root) |
| 6.3.3 | L2 | Parcial | C | MFA "conforme risco", sem regra de quando é obrigatório |
| 6.3.4 | L2 | Falta | — | Sem caminho de autenticação não documentado |
| 6.3.5 | L3 | Falta | — | Aviso ao usuário de tentativa suspeita |
| 6.3.6 | L3 | Falta | — | E-mail não é fator de autenticação |
| 6.3.7 | L3 | Falta | — | Aviso ao usuário de mudança de credencial |
| 6.3.8 | L3 | Parcial | C | Enumeração "mitigada"; falta cobrir cadastro, reset e tempo de resposta |
| 6.4.1 | L1 | Falta | — | Senha inicial e código de ativação aleatórios, de uso único e com prazo |
| 6.4.2 | L1 | Falta | — | Sem pergunta secreta |
| 6.4.3 | L2 | Falta | — | Reset de senha não contorna o MFA |
| 6.4.4 | L2 | Falta | — | Perda de fator exige prova de identidade |
| 6.4.5 | L3 | Falta | — | Aviso de renovação de fator que expira |
| 6.4.6 | L3 | Falta | — | Administrador inicia o reset, mas não escolhe a senha |
| 6.5.1 | L2 | Falta | — | Código de uso único vale uma vez |
| 6.5.2 | L2 | Falta | — | Código de recuperação guardado com hash |
| 6.5.3 | L2 | Falta | — | Código e semente gerados por fonte segura |
| 6.5.4 | L2 | Falta | — | Entropia mínima do código |
| 6.5.5 | L2 | Falta | — | Prazo do código (10 min fora de banda) |
| 6.5.6 | L3 | Falta | — | Fator pode ser revogado |
| 6.5.7 | L3 | Não se aplica | — | Sem biometria própria |
| 6.5.8 | L3 | Falta | — | TOTP conferido com hora de fonte confiável |
| 6.6.1 | L2 | Falta | — | OTP por SMS só com telefone validado e alternativa mais forte |
| 6.6.2 | L2 | Falta | — | Código preso ao pedido que o gerou |
| 6.6.3 | L2 | Falta | — | Rate limit no código fora de banda |
| 6.6.4 | L3 | Não se aplica | — | Sem MFA por push |
| 6.7.1 | L3 | Não se aplica | — | Sem autenticador criptográfico próprio |
| 6.7.2 | L3 | Não se aplica | — | Sem autenticador criptográfico próprio |
| 6.8.1 | L2 | Falta | — | Identidade não pode ser forjada por outro provedor (mesmo identificador) |
| 6.8.2 | L2 | Falta | — | Assinatura da asserção sempre validada |
| 6.8.3 | L2 | Não se aplica | — | Sem SAML |
| 6.8.4 | L2 | Falta | — | Força e recência da autenticação conferidas no retorno do provedor |

### V7 Sessão

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 7.1.1 | L2 | Falta | — | Tempo ocioso e tempo máximo de sessão documentados |
| 7.1.2 | L2 | Falta | — | Número de sessões simultâneas definido |
| 7.1.3 | L2 | Falta | — | Sessões federadas documentadas |
| 7.2.1 | L1 | Coberto | C |  |
| 7.2.2 | L1 | Parcial | C | Token dinâmico, nunca chave fixa |
| 7.2.3 | L1 | Falta | — | Token de referência com 128 bits de fonte segura |
| 7.2.4 | L1 | Coberto | C |  |
| 7.3.1 | L2 | Parcial | C | "Expiração" citada sem tempo ocioso |
| 7.3.2 | L2 | Falta | — | Tempo máximo absoluto de sessão |
| 7.4.1 | L1 | Parcial | C, R | Logout e expiração invalidam no servidor (hoje "testados", sem critério) |
| 7.4.2 | L1 | Parcial | D | Sessões encerradas quando a conta é desativada |
| 7.4.3 | L2 | Falta | — | Encerrar as outras sessões após troca de senha ou de fator |
| 7.4.4 | L2 | Falta | — | Logout visível em toda página autenticada |
| 7.4.5 | L2 | Falta | — | Administrador encerra sessões de um usuário ou de todos |
| 7.5.1 | L2 | Parcial | C | Reautenticação é P2 e "quando apropriado" |
| 7.5.2 | L2 | Falta | — | Usuário vê e encerra as próprias sessões |
| 7.5.3 | L3 | Parcial | C | Verificação extra em operação muito sensível |
| 7.6.1 | L2 | Falta | — | Tempo de sessão coerente entre aplicação e provedor de identidade |
| 7.6.2 | L2 | Falta | — | Sessão só nasce com ação do usuário |

### V8 Autorização

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 8.1.1 | L1 | Coberto | D |  |
| 8.1.2 | L2 | Parcial | D | Regras por campo documentadas (hoje só o teste BOPLA) |
| 8.1.3 | L3 | Falta | — | Atributos de contexto usados em decisão documentados |
| 8.1.4 | L3 | Falta | — | Uso de contexto na decisão documentado |
| 8.2.1 | L1 | Coberto | D |  |
| 8.2.2 | L1 | Coberto | D |  |
| 8.2.3 | L2 | Coberto | D |  |
| 8.2.4 | L3 | Falta | — | Controle adaptativo por contexto |
| 8.3.1 | L1 | Coberto | C, D |  |
| 8.3.2 | L3 | Parcial | D, O | Mudança de permissão vale na hora (token autocontido atrasa) |
| 8.3.3 | L3 | Coberto | K, M, N |  |
| 8.4.1 | L2 | Coberto | D |  |
| 8.4.2 | L3 | Parcial | Q | Painel administrativo com camadas além de MFA |

### V9 Tokens autocontidos (JWT)

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 9.1.1 | L1 | Falta | — | Assinatura do token validada antes de usar o conteúdo |
| 9.1.2 | L1 | Falta | — | Lista fechada de algoritmos, sem none |
| 9.1.3 | L1 | Falta | — | Chave de validação só de fonte pré-configurada |
| 9.2.1 | L1 | Falta | — | exp e nbf conferidos |
| 9.2.2 | L2 | Falta | — | Tipo e finalidade do token conferidos |
| 9.2.3 | L2 | Falta | — | Audiência (aud) conferida |
| 9.2.4 | L2 | Falta | — | Mesma chave para audiências diferentes exige restrição de audiência |

### V10 OAuth e OIDC

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 10.1.1 | L2 | Falta | — | Token só chega a quem precisa (refresh fora do navegador) |
| 10.1.2 | L2 | Falta | — | Retorno do provedor preso à sessão que iniciou o fluxo |
| 10.2.1 | L2 | Falta | — | PKCE ou state contra CSRF no fluxo de código |
| 10.2.2 | L2 | Falta | — | Defesa contra mistura de provedores |
| 10.2.3 | L3 | Falta | — | Cliente pede só os escopos necessários |
| 10.3.1 | L2 | Falta | — | API só aceita token destinado a ela |
| 10.3.2 | L2 | Falta | — | Decisão baseada nas claims do token |
| 10.3.3 | L2 | Falta | — | Usuário identificado por claim que não muda de dono (iss + sub) |
| 10.3.4 | L2 | Falta | — | Força e recência conferidas no token |
| 10.3.5 | L3 | Falta | — | Token preso ao remetente (mTLS ou DPoP) |
| 10.4.1 | L1 | Não se aplica | — | Exigência do provedor de identidade (conferir na configuração) |
| 10.4.2 | L1 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.3 | L1 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.4 | L1 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.5 | L1 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.6 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.7 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.8 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.9 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.10 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.11 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.12 | L3 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.13 | L3 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.14 | L3 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.15 | L3 | Não se aplica | — | Exigência do provedor de identidade |
| 10.4.16 | L3 | Não se aplica | — | Exigência do provedor de identidade |
| 10.5.1 | L2 | Falta | — | nonce do ID Token conferido |
| 10.5.2 | L2 | Falta | — | Usuário identificado por sub |
| 10.5.3 | L2 | Falta | — | Metadados do provedor conferidos contra o emissor |
| 10.5.4 | L2 | Falta | — | aud do ID Token igual ao client_id |
| 10.5.5 | L2 | Falta | — | Logout por canal de retaguarda validado |
| 10.6.1 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.6.2 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.7.1 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.7.2 | L2 | Não se aplica | — | Exigência do provedor de identidade |
| 10.7.3 | L2 | Não se aplica | — | Exigência do provedor de identidade |

### V11 Criptografia

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 11.1.1 | L2 | Coberto | H |  |
| 11.1.2 | L2 | Coberto | H |  |
| 11.1.3 | L3 | Parcial | H | Descoberta automática de uso de criptografia |
| 11.1.4 | L3 | Coberto | H |  |
| 11.2.1 | L2 | Parcial | H | Só implementação validada (hoje "nunca inventar primitiva") |
| 11.2.2 | L2 | Coberto | H |  |
| 11.2.3 | L2 | Falta | — | Mínimo de 128 bits de segurança |
| 11.2.4 | L3 | Falta | — | Comparação e operação em tempo constante |
| 11.2.5 | L3 | Falta | — | Falha criptográfica sem vazar informação (padding oracle) |
| 11.3.1 | L1 | Falta | — | Sem modo ECB nem padding fraco |
| 11.3.2 | L1 | Parcial | H | Só cifra e modo aprovados (AES-GCM) |
| 11.3.3 | L2 | Falta | — | Cifra autenticada |
| 11.3.4 | L3 | Parcial | H | Nonce e IV nunca reutilizados |
| 11.3.5 | L3 | Falta | — | Cifrar e depois autenticar |
| 11.4.1 | L1 | Falta | — | Só hash aprovado; MD5 e SHA-1 proibidos |
| 11.4.2 | L2 | Coberto | C, H |  |
| 11.4.3 | L2 | Falta | — | Hash de assinatura resistente a colisão |
| 11.4.4 | L2 | Falta | — | Derivação de chave a partir de senha com função aprovada |
| 11.5.1 | L2 | Falta | — | Valor não adivinhável vem de fonte segura, com 128 bits |
| 11.5.2 | L3 | Falta | — | Gerador aleatório seguro sob carga |
| 11.6.1 | L2 | Parcial | H | Algoritmos aprovados para chave e assinatura |
| 11.6.2 | L3 | Parcial | H | Troca de chaves com parâmetros seguros |
| 11.7.1 | L3 | Não se aplica | — | Cifra de memória fora do alcance em nuvem gerenciada |
| 11.7.2 | L3 | Falta | — | Dado sensível exposto o mínimo durante o processamento |

### V12 Comunicação segura

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 12.1.1 | L1 | Parcial | H, R | Versão de TLS registrada, mas não exigida (1.2 e 1.3) |
| 12.1.2 | L2 | Parcial | R | Cipher suites registradas, mas não exigidas |
| 12.1.3 | L2 | Parcial | N | Certificado de cliente mTLS validado |
| 12.1.4 | L3 | Falta | — | Revogação de certificado (OCSP stapling) |
| 12.1.5 | L3 | Falta | — | Encrypted Client Hello |
| 12.2.1 | L1 | Coberto | G, H |  |
| 12.2.2 | L1 | Parcial | I | Certificado publicamente confiável |
| 12.3.1 | L2 | Coberto | H |  |
| 12.3.2 | L2 | Falta | — | Cliente TLS valida o certificado do servidor (inclusive o do banco) |
| 12.3.3 | L2 | Parcial | N | TLS entre serviços internos |
| 12.3.4 | L2 | Falta | — | Certificado interno confiável ou fixado |
| 12.3.5 | L3 | Coberto | N |  |

### V13 Configuração

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 13.1.1 | L2 | Parcial | A, F | Necessidades de comunicação e serviços externos documentados |
| 13.1.2 | L3 | Parcial | E | Limite de conexões por serviço documentado |
| 13.1.3 | L3 | Falta | — | Estratégia de liberação de recursos por serviço externo |
| 13.1.4 | L3 | Coberto | B |  |
| 13.2.1 | L2 | Coberto | N |  |
| 13.2.2 | L2 | Coberto | A, E |  |
| 13.2.3 | L2 | Falta | — | Sem credencial padrão em serviço |
| 13.2.4 | L2 | Parcial | F | Lista de destinos de saída permitidos (hoje só SSRF) |
| 13.2.5 | L2 | Falta | — | Servidor web com lista de destinos permitidos |
| 13.2.6 | L3 | Parcial | E | Conexão segue a configuração documentada |
| 13.3.1 | L2 | Coberto | B |  |
| 13.3.2 | L2 | Coberto | B |  |
| 13.3.3 | L3 | Parcial | B, H | Operação criptográfica em módulo isolado |
| 13.3.4 | L3 | Coberto | B |  |
| 13.4.1 | L1 | Coberto | R |  |
| 13.4.2 | L2 | Falta | — | Modo debug desligado em produção |
| 13.4.3 | L2 | Parcial | R | Listagem de diretório desligada |
| 13.4.4 | L2 | Falta | — | Método TRACE desligado |
| 13.4.5 | L2 | Parcial | F | Documentação de API e endpoint de monitoramento não expostos |
| 13.4.6 | L3 | Falta | — | Versão de componente não exposta |
| 13.4.7 | L3 | Falta | — | Servidor entrega só extensões permitidas |

### V14 Proteção de dados

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 14.1.1 | L2 | Coberto | A |  |
| 14.1.2 | L2 | Parcial | A, H | Requisitos de proteção por nível de dado |
| 14.2.1 | L1 | Parcial | C | Dado sensível fora de URL (hoje nota, não controle) |
| 14.2.2 | L2 | Coberto | O |  |
| 14.2.3 | L2 | Falta | — | Dado sensível não vai para rastreador de terceiro |
| 14.2.4 | L2 | Parcial | H | Controles por nível de proteção aplicados |
| 14.2.5 | L3 | Parcial | O | Cache só guarda resposta do tipo esperado (web cache deception) |
| 14.2.6 | L3 | Coberto | F |  |
| 14.2.7 | L3 | Coberto | H |  |
| 14.2.8 | L3 | Falta | — | Metadado de arquivo enviado removido |
| 14.3.1 | L1 | Falta | — | Dado autenticado limpo do navegador no logout (Clear-Site-Data) |
| 14.3.2 | L2 | Parcial | O | Cache-Control: no-store em dado sensível |
| 14.3.3 | L2 | Coberto | G |  |

### V15 Código e arquitetura seguros

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 15.1.1 | L1 | Parcial | J | Prazo de correção de componente vulnerável por risco |
| 15.1.2 | L2 | Coberto | I |  |
| 15.1.3 | L2 | Parcial | F | Funções caras identificadas e protegidas |
| 15.1.4 | L3 | Falta | — | Componentes de risco destacados |
| 15.1.5 | L3 | Falta | — | Funcionalidade perigosa destacada |
| 15.2.1 | L1 | Parcial | I, J | Nenhum componente fora do prazo de correção |
| 15.2.2 | L2 | Parcial | F, K | Defesa contra perda de disponibilidade em função cara |
| 15.2.3 | L2 | Parcial | F | Produção sem código de teste, exemplo ou desenvolvimento |
| 15.2.4 | L3 | Parcial | I | Dependência vem do repositório esperado (dependency confusion) |
| 15.2.5 | L3 | Falta | — | Proteção extra (sandbox, isolamento) em parte perigosa |
| 15.3.1 | L1 | Coberto | F |  |
| 15.3.2 | L2 | Coberto | F |  |
| 15.3.3 | L2 | Coberto | D, F |  |
| 15.3.4 | L2 | Falta | — | IP original repassado por campo confiável |
| 15.3.5 | L2 | Falta | — | Comparação estrita de tipo |
| 15.3.6 | L2 | Falta | — | Prototype pollution |
| 15.3.7 | L2 | Falta | — | HTTP parameter pollution |
| 15.4.1 | L3 | Não se aplica | — | Sem código multithread |
| 15.4.2 | L3 | Coberto | S |  |
| 15.4.3 | L3 | Não se aplica | — | Sem código multithread |
| 15.4.4 | L3 | Parcial | M | Justiça de recursos entre tenants |

### V16 Logs e tratamento de erro

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 16.1.1 | L2 | Falta | — | Inventário de logs: evento, formato, destino, acesso e retenção |
| 16.2.1 | L2 | Parcial | J, S | Quando, onde, quem e o quê em todo registro |
| 16.2.2 | L2 | Falta | — | Relógios sincronizados e hora em UTC |
| 16.2.3 | L2 | Falta | — | Log só vai para destino do inventário |
| 16.2.4 | L2 | Falta | — | Formato comum, correlacionável |
| 16.2.5 | L2 | Coberto | H |  |
| 16.3.1 | L2 | Coberto | J |  |
| 16.3.2 | L2 | Coberto | J |  |
| 16.3.3 | L2 | Falta | — | Tentativa de contornar controle é registrada |
| 16.3.4 | L2 | Parcial | J | Erro inesperado e falha de controle registrados |
| 16.4.1 | L2 | Falta | — | Log injection |
| 16.4.2 | L2 | Coberto | J |  |
| 16.4.3 | L2 | Falta | — | Log enviado a sistema separado |
| 16.5.1 | L2 | Coberto | F |  |
| 16.5.2 | L2 | Coberto | N |  |
| 16.5.3 | L2 | Coberto | F |  |
| 16.5.4 | L3 | Falta | — | Tratador de último recurso para exceção não tratada |

### V17 WebRTC

| ASVS | Nível | Situação | Seção da Matriz | O que falta |
| --- | --- | --- | --- | --- |
| 17.1.1 | L2 | Não se aplica | — | Sem WebRTC |
| 17.1.2 | L3 | Não se aplica | — | Sem WebRTC |
| 17.2.1 | L2 | Não se aplica | — | Sem WebRTC |
| 17.2.2 | L2 | Não se aplica | — | Sem WebRTC |
| 17.2.3 | L2 | Não se aplica | — | Sem WebRTC |
| 17.2.4 | L2 | Não se aplica | — | Sem WebRTC |
| 17.2.5 | L3 | Não se aplica | — | Sem WebRTC |
| 17.2.6 | L3 | Não se aplica | — | Sem WebRTC |
| 17.2.7 | L3 | Não se aplica | — | Sem WebRTC |
| 17.2.8 | L3 | Não se aplica | — | Sem WebRTC |
| 17.3.1 | L2 | Não se aplica | — | Sem WebRTC |
| 17.3.2 | L2 | Não se aplica | — | Sem WebRTC |

## 7. Decisões pendentes

Todas decididas por Matheus em 29/12/2026 e aplicadas na reescrita: nível-alvo L1 e L2 completos com L3 por risco; controles novos no fim de cada seção e seções novas U, V e W; seção E renomeada para "Banco de dados (Postgres)"; os 51 "não se aplica" confirmados e listados na Matriz; os parciais viraram critério na linha existente.

1. **Nível-alvo.** Proposta: a Matriz passa a exigir todo o L1 e o L2 do ASVS, e o L3 só onde o risco pedir (autenticação de administrador, dinheiro, dado sensível).
2. **Onde entram os controles novos.** Proposta, sem renumerar nada:
   - política de senha, ciclo da conta, MFA e tempos de sessão: fim da seção C;
   - frontend, cookies e arquivos: fim da seção G;
   - API, injeções e WebSocket: fim da seção F;
   - logs: fim da seção J;
   - criptografia: fim da seção H;
   - seção nova **U. Tokens, OAuth e identidade federada**;
   - seção nova **V. Redes e protocolos**;
   - seção nova **W. Pessoas, contas e continuidade** (engenharia social, máquina do desenvolvedor, ponto único de falha, fornecedor).
3. **Seção E.** Renomear para "Banco de dados (Postgres)" e mover o que é específico de provedor para notas, mantendo os IDs.
4. **Não se aplica.** Confirmar os 51 candidatos (WebRTC, LDAP, SAML, memória não gerenciada e os requisitos que são do provedor de identidade).
5. **Parciais.** Cada um dos 71 vira critério verificável na linha existente, sem criar linha nova.

## 8. Conferência após a reescrita (31/12/2026)

Reescrita concluída nas dez etapas do plano (`docs/plans/2026-12-29-reescrita-da-matriz.md`), commits de 138602e a 5071988 e o commit de fechamento. Cada um dos 238 requisitos marcados como Falta ou Parcial em 29/12 foi conferido contra a Matriz reescrita:

- **Resolvido (229):** existe linha com critério verificável que exige o mesmo; na maior parte, a linha cita o ID do ASVS entre parênteses.
- **Justificado (9):** requisito de L3 fora do nível-alvo (L1 e L2 completos; L3 só em perfil privilegiado, dinheiro ou dado sensível), com a condição que o faz entrar.
- Os 51 "Não se aplica" ganharam seção própria na Matriz ("O que não se aplica, e por quê"), para que a omissão seja decisão e não esquecimento.

| Capítulo | Resolvidos | Justificados |
| --- | ---: | ---: |
| V1 | 17 | 0 |
| V2 | 6 | 0 |
| V3 | 27 | 1 |
| V4 | 16 | 0 |
| V5 | 11 | 0 |
| V6 | 40 | 2 |
| V7 | 17 | 0 |
| V8 | 6 | 0 |
| V9 | 7 | 0 |
| V10 | 15 | 0 |
| V11 | 15 | 3 |
| V12 | 8 | 1 |
| V13 | 13 | 1 |
| V14 | 8 | 0 |
| V15 | 13 | 1 |
| V16 | 10 | 0 |

| ASVS | Nível | Situação em 29/12 | Situação em 31/12 | Seção | Observação |
| --- | --- | --- | --- | --- | --- |
| 1.1.1 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.1.2 | L2 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.2.1 | L1 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.2.2 | L1 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.2.3 | L1 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.2.9 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.2.10 | L3 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.3.1 | L1 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.3.2 | L1 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.3.3 | L2 | Parcial | Resolvido | F, G | Sanitização por contexto perigoso nas linhas Outras injeções (F) e XSS e Uploads (G) |
| 1.3.4 | L2 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.3.5 | L2 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 1.3.7 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.3.11 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.3.12 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.5.1 | L1 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 1.5.3 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 2.1.1 | L1 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 2.1.2 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 2.2.3 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 2.3.5 | L3 | Parcial | Resolvido | S | Controle com o ID do ASVS citado na linha |
| 2.4.1 | L2 | Parcial | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 2.4.2 | L3 | Falta | Resolvido | S | Controle com o ID do ASVS citado na linha |
| 3.1.1 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.2.1 | L1 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 3.2.2 | L1 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.2.3 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.3.1 | L1 | Parcial | Resolvido | C | Linha Cookies: `__Host-` e `Secure` |
| 3.3.2 | L2 | Parcial | Resolvido | C, G | Linhas Cookies (C) e CSRF (G): `SameSite=Lax` ou `Strict` |
| 3.3.3 | L2 | Falta | Resolvido | C | Linha Cookies: prefixo `__Host-` |
| 3.3.4 | L2 | Parcial | Resolvido | C | Linha Cookies: `HttpOnly`; linha Transporte e guarda do token (U): token só por `Set-Cookie` |
| 3.3.5 | L3 | Falta | Justificado | — | L3; tamanho de cookie não é risco das plataformas-alvo; entra se um cookie passar de 4 KB |
| 3.4.1 | L1 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.4.2 | L1 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 3.4.3 | L2 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.4.6 | L2 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.4.7 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.4.8 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.1 | L1 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.2 | L1 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.3 | L1 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 3.5.4 | L2 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.5 | L2 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.6 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.7 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.5.8 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.6.1 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 3.7.2 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 3.7.3 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 3.7.4 | L3 | Falta | Resolvido | G | Linha Security headers: preload em L3 |
| 3.7.5 | L3 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 4.1.1 | L1 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.1.2 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.1.3 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.1.4 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.1.5 | L3 | Parcial | Resolvido | H, F | Assinaturas e integridade (H) e Webhooks de entrada (F): assinatura por mensagem |
| 4.2.1 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.2.2 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.2.3 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.2.4 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.2.5 | L3 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.3.1 | L2 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.3.2 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.4.1 | L1 | Parcial | Resolvido | F, G | Controle com o ID do ASVS citado na linha |
| 4.4.2 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.4.3 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 4.4.4 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 5.1.1 | L2 | Parcial | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 5.2.2 | L1 | Parcial | Resolvido | G | Linha Uploads: conteúdo real conferido (magic bytes) |
| 5.2.3 | L2 | Falta | Resolvido | G | Linha Uploads: tamanho descompactado e número de arquivos |
| 5.2.4 | L3 | Falta | Resolvido | G, F | Uploads (G) e Rate limit e quotas (F): cota por usuário |
| 5.2.5 | L3 | Falta | Resolvido | G | Linha Uploads: compactado com symlink ou caminho recusado |
| 5.2.6 | L3 | Falta | Resolvido | G | Linha Uploads: limite de pixels e de páginas |
| 5.3.1 | L1 | Falta | Resolvido | G | Linha Uploads: arquivo servido de outra origem, nunca executado |
| 5.3.3 | L3 | Falta | Resolvido | G | Linha Uploads: caminho informado ignorado (zip slip) |
| 5.4.1 | L2 | Parcial | Resolvido | F, G | Controle com o ID do ASVS citado na linha |
| 5.4.2 | L2 | Falta | Resolvido | F, G | Controle com o ID do ASVS citado na linha |
| 5.4.3 | L2 | Falta | Resolvido | G | Controle com o ID do ASVS citado na linha |
| 6.1.1 | L1 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.1.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.1.3 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.1 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.2 | L1 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.3 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.4 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.5 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.6 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.7 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.8 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.9 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.10 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.11 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.2.12 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.1 | L1 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.2 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.3 | L2 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.4 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.5 | L3 | Falta | Justificado | — | L3; aviso de tentativa suspeita entra com o perfil privilegiado (seção Q) quando a plataforma tiver; evento já existe no catálogo de J |
| 6.3.6 | L3 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.7 | L3 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.3.8 | L3 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.4.1 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.4.2 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.4.3 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.4.4 | L2 | Falta | Resolvido | C, W | Controle com o ID do ASVS citado na linha |
| 6.4.5 | L3 | Falta | Justificado | — | L3; aviso de fator que expira só se a plataforma usar fator com validade; registrar quando se aplicar |
| 6.4.6 | L3 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.1 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.3 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.4 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.5 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.6 | L3 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.5.8 | L3 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.6.1 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.6.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.6.3 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 6.8.1 | L2 | Falta | Resolvido | C, U | Controle com o ID do ASVS citado na linha |
| 6.8.2 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 6.8.4 | L2 | Falta | Resolvido | C, U | Controle com o ID do ASVS citado na linha |
| 7.1.1 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.1.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.1.3 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.2.2 | L1 | Parcial | Resolvido | C, U | Controle com o ID do ASVS citado na linha |
| 7.2.3 | L1 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.3.1 | L2 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.3.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.4.1 | L1 | Parcial | Resolvido | C, U | Controle com o ID do ASVS citado na linha |
| 7.4.2 | L1 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.4.3 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.4.4 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.4.5 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.5.1 | L2 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.5.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.5.3 | L3 | Parcial | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.6.1 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 7.6.2 | L2 | Falta | Resolvido | C | Controle com o ID do ASVS citado na linha |
| 8.1.2 | L2 | Parcial | Resolvido | D | Controle com o ID do ASVS citado na linha |
| 8.1.3 | L3 | Falta | Resolvido | D | Controle com o ID do ASVS citado na linha |
| 8.1.4 | L3 | Falta | Resolvido | D | Controle com o ID do ASVS citado na linha |
| 8.2.4 | L3 | Falta | Resolvido | D | Controle com o ID do ASVS citado na linha |
| 8.3.2 | L3 | Parcial | Resolvido | D | Controle com o ID do ASVS citado na linha |
| 8.4.2 | L3 | Parcial | Resolvido | D | Controle com o ID do ASVS citado na linha |
| 9.1.1 | L1 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 9.1.2 | L1 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 9.1.3 | L1 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 9.2.1 | L1 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 9.2.2 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 9.2.3 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 9.2.4 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.1.1 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.1.2 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.2.1 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.2.2 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.2.3 | L3 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.3.1 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.3.2 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.3.3 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.3.4 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.3.5 | L3 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.5.1 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.5.2 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.5.3 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.5.4 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 10.5.5 | L2 | Falta | Resolvido | U | Controle com o ID do ASVS citado na linha |
| 11.1.3 | L3 | Parcial | Justificado | H | L3; descoberta automática de uso de criptografia fica como evolução do inventário (CBOM) da seção H |
| 11.2.1 | L2 | Parcial | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.2.3 | L2 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.2.4 | L3 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.2.5 | L3 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.3.1 | L1 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.3.2 | L1 | Parcial | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.3.3 | L2 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.3.4 | L3 | Parcial | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.3.5 | L3 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.4.1 | L1 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.4.3 | L2 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.4.4 | L2 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.5.1 | L2 | Falta | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.5.2 | L3 | Falta | Justificado | H | L3; a linha Valor não adivinhável exige o CSPRNG da plataforma, que atende sob carga nas linguagens-alvo; teste de carga do gerador só se houver gerador próprio |
| 11.6.1 | L2 | Parcial | Resolvido | H | Linhas Mínimo de 128 bits de segurança e Cifra autenticada: só algoritmos aprovados para chave e assinatura |
| 11.6.2 | L3 | Parcial | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 11.7.2 | L3 | Falta | Justificado | H | L3; minimização durante o processamento coberta em parte por Dados sensíveis e Classificação; cifra imediata após uso entra com dado de alto impacto |
| 12.1.1 | L1 | Parcial | Resolvido | H | Linha TLS em trânsito: TLS 1.3 por padrão, 1.2 só por compatibilidade |
| 12.1.2 | L2 | Parcial | Resolvido | H | Linha TLS em trânsito: só suites AEAD, ECDHE em 1.2 |
| 12.1.3 | L2 | Parcial | Resolvido | U, N | Token preso ao remetente (U) e Autenticação entre serviços (N): certificado de cliente validado antes de usar a identidade |
| 12.1.4 | L3 | Falta | Resolvido | H | Linha Certificados: revogação e OCSP stapling |
| 12.1.5 | L3 | Falta | Justificado | — | L3; Encrypted Client Hello depende da borda e do navegador; registrar quando o provedor permitir |
| 12.2.2 | L1 | Parcial | Resolvido | H | Linha Certificados: autoridade pública, SAN, ACME, CAA |
| 12.3.2 | L2 | Falta | Resolvido | H, E | TLS em trânsito (H) e Conexão só com TLS verificado (E): cliente valida cadeia e nome |
| 12.3.3 | L2 | Parcial | Resolvido | H, V | TLS em trânsito (H) e Protocolo sem cifra proibido (V): TLS entre serviços internos |
| 12.3.4 | L2 | Falta | Resolvido | H | Linha Certificado interno confiável ou fixado |
| 13.1.1 | L2 | Parcial | Resolvido | A, F | Controle com o ID do ASVS citado na linha |
| 13.1.2 | L3 | Parcial | Resolvido | A | Controle com o ID do ASVS citado na linha |
| 13.1.3 | L3 | Falta | Resolvido | A | Controle com o ID do ASVS citado na linha |
| 13.2.3 | L2 | Falta | Resolvido | I | Controle com o ID do ASVS citado na linha |
| 13.2.4 | L2 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 13.2.5 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 13.2.6 | L3 | Parcial | Resolvido | A, E | Comunicações e serviços externos (A) e Usuário de banco da aplicação (E): conexão segue a configuração documentada |
| 13.3.3 | L3 | Parcial | Justificado | H, B | L3; chaves no KMS ou cofre (Gestão de chaves, Dados sensíveis); HSM só quando dinheiro ou dado sensível pedir |
| 13.4.2 | L2 | Falta | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 13.4.3 | L2 | Parcial | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 13.4.4 | L2 | Falta | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 13.4.5 | L2 | Parcial | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 13.4.6 | L3 | Falta | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 13.4.7 | L3 | Falta | Resolvido | F, I | Controle com o ID do ASVS citado na linha |
| 14.1.2 | L2 | Parcial | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 14.2.1 | L1 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 14.2.3 | L2 | Falta | Resolvido | F, G | Controle com o ID do ASVS citado na linha |
| 14.2.4 | L2 | Parcial | Resolvido | H | Controle com o ID do ASVS citado na linha |
| 14.2.5 | L3 | Parcial | Resolvido | F, O | Controle com o ID do ASVS citado na linha |
| 14.2.8 | L3 | Falta | Resolvido | G, H | Controle com o ID do ASVS citado na linha |
| 14.3.1 | L1 | Falta | Resolvido | C | Linha Logout e fim de sessão: dado autenticado limpo do navegador, `Clear-Site-Data` |
| 14.3.2 | L2 | Parcial | Resolvido | F | Linha Dado sensível, cache e rastreadores: `Cache-Control: no-store` |
| 15.1.1 | L1 | Parcial | Resolvido | I | Controle com o ID do ASVS citado na linha |
| 15.1.3 | L2 | Parcial | Resolvido | A, F, O | Controle com o ID do ASVS citado na linha |
| 15.1.4 | L3 | Falta | Resolvido | A | Controle com o ID do ASVS citado na linha |
| 15.1.5 | L3 | Falta | Resolvido | A | Controle com o ID do ASVS citado na linha |
| 15.2.1 | L1 | Parcial | Resolvido | I | Linha Prazo de correção por risco |
| 15.2.2 | L2 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 15.2.3 | L2 | Parcial | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 15.2.4 | L3 | Parcial | Resolvido | I | Linha Dependência do repositório esperado |
| 15.2.5 | L3 | Falta | Justificado | A, K | L3; funcionalidade perigosa listada em A; isolamento (sandbox) exigido em K para código gerado; demais casos entram quando houver execução de conteúdo externo |
| 15.3.4 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 15.3.5 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 15.3.6 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 15.3.7 | L2 | Falta | Resolvido | F | Controle com o ID do ASVS citado na linha |
| 15.4.4 | L3 | Parcial | Resolvido | M, F | Limites por tenant (M) e Rate limit e quotas (F): justiça de recursos entre tenants |
| 16.1.1 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.2.1 | L2 | Parcial | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.2.2 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.2.3 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.2.4 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.3.3 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.3.4 | L2 | Parcial | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.4.1 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.4.3 | L2 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |
| 16.5.4 | L3 | Falta | Resolvido | J | Controle com o ID do ASVS citado na linha |

## Fontes

- [OWASP ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/master/5.0) — repositório oficial, commit `55c2dab`, arquivo CSV da versão 5.0.0 (345 requisitos)
- [OWASP Web Security Testing Guide](https://github.com/OWASP/wstg) — repositório oficial, commit `461bf5e`
- [Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca) — commit `9681127`
