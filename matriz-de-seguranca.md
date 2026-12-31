# Matriz de Segurança

> 🛡️ Matriz padrão para avaliar a segurança de cada plataforma. Marcar um controle como concluído exige evidência verificável: configuração, teste, captura sanitizada, log ou revisão de código. "Está implementado" sem teste não é evidência.

## Como utilizar

**Status por controle:** Não avaliado · Em andamento · Conforme · Não conforme · Não aplicável.

**Prioridade:** P0 = bloqueia publicação se não houver mitigação; P1 = alto risco, corrigir antes do release sempre que possível; P2 = importante; P3 = melhoria contextual.

Cada linha deve receber status, responsável, evidência, data da revisão e ação corretiva. Não guardar valores de tokens, cookies, senhas ou chaves na matriz.

## Quais seções se aplicam

As seções A a J, V e W valem para toda plataforma. As demais são ligadas pela arquitetura escolhida ([Framework, seção 3.11](https://github.com/mathpr9-code/framework-plataformas/blob/main/docs/partes/06-canvas-e-seguranca-por-decisao.md)):

| Se a plataforma tem | Seção obrigatória |
| --- | --- |
| IA | K |
| Fila, jobs ou agendador | M |
| Mais de um serviço, ou módulo com dado sensível | N |
| Pool de conexões, cache, importação ou exportação | O |
| Dado pessoal | P |
| Painel administrativo ou acesso de suporte | Q |
| Deploy público, ou mudança de autenticação, API, domínio ou storage | R |
| Fluxo de negócio com mudança de estado, impacto financeiro, operacional, de acesso, estoque, reserva ou aprovação | S |
| Primeira revisão de uma plataforma, ou reavaliação com pendências | T |
| Token autocontido (JWT), login com provedor externo (OAuth/OIDC), API consumida por terceiro com token, ou a plataforma é provedor de identidade | U |

## Cobertura por referência

Onde cada risco das listas da OWASP é tratado nesta matriz. Serve para conferir que nada da lista ficou sem controle.

| OWASP Top 10:2025 | Seções |
| --- | --- |
| A01 Broken Access Control (inclui SSRF) | C, D, E, F (SSRF), Q |
| A02 Security Misconfiguration | G, I, O, V |
| A03 Software Supply Chain Failures | I, B.1, K |
| A04 Cryptographic Failures | H, B |
| A05 Injection | F, G, E |
| A06 Insecure Design | A, S e o canvas do Framework |
| A07 Authentication Failures | C, U |
| A08 Software or Data Integrity Failures | I, M, O |
| A09 Security Logging and Alerting Failures | J, W |
| A10 Mishandling of Exceptional Conditions | F (falha fechada), M, e a seção 3.6 do Framework |

| OWASP ASVS 5.0 (capítulo) | Seções |
| --- | --- |
| V1 Codificação e sanitização | F, G, E |
| V2 Validação e lógica de negócio | F, S, I (anti-robô) |
| V3 Segurança do frontend web | G, F (cookies e CORS em C e F) |
| V4 API e serviços web | F, D |
| V5 Arquivos | G (upload), O (importação), E (armazenamento de objetos) |
| V6 Autenticação | C, W (recuperação pelo suporte, phishing de administrador) |
| V7 Sessão | C |
| V8 Autorização | D, E (RLS), Q |
| V9 Tokens autocontidos | U |
| V10 OAuth e OIDC | U |
| V11 Criptografia | H |
| V12 Comunicação segura | H (TLS em trânsito, certificados), V, N |
| V13 Configuração | A (comunicações), B (segredos), I (superfície do servidor), V |
| V14 Proteção de dados | H (classificação, dados sensíveis), F (cache e rastreadores), P |
| V15 Código e arquitetura seguros | A, I, O, F |
| V16 Logs e tratamento de erro | J, F (erros) |
| V17 WebRTC | Não se aplica enquanto a plataforma não tiver áudio ou vídeo em tempo real; registrar com motivo |

| OWASP API Security Top 10:2023 | Seções |
| --- | --- |
| API1 Broken Object Level Authorization | D |
| API2 Broken Authentication | C, U |
| API3 Broken Object Property Level Authorization | D, F |
| API4 Unrestricted Resource Consumption | F, K, M |
| API5 Broken Function Level Authorization | D, Q |
| API6 Unrestricted Access to Sensitive Business Flows | F, S |
| API7 Server Side Request Forgery | F |
| API8 Security Misconfiguration | G, I |
| API9 Improper Inventory Management | F |
| API10 Unsafe Consumption of APIs | F |

| OWASP Top 10 para aplicações com LLM (edição 2026, publicada em 3/8/2026) | Controle na seção K |
| --- | --- |
| LLM01 Prompt Injection | Prompt Injection |
| LLM02 Sensitive Information Disclosure | Data leakage |
| LLM03 Excessive Agency (subiu de 6 para 3) | Excessive agency; Tool authorization; Menor agência |
| LLM04 Supply Chain | Cadeia de suprimentos de modelos |
| LLM05 Data and Model Poisoning | Memória e base de conhecimento |
| LLM06 Unbounded Consumption (subiu de 10 para 6) | Cost/DoS |
| LLM07 Misinformation (subiu de 9 para 7) | Resposta sem suporte |
| LLM08 Hidden Context Exposure (era System Prompt Leakage; escopo ampliado para tudo que entra no contexto e o usuário não vê) | Vazamento de prompt de sistema |
| LLM09 Vector and Embedding Weaknesses | Vetores e embeddings; RAG access control |
| LLM10 Improper Output Handling (caiu de 5 para 10) | Output handling |

A edição 2026 substitui a 2025 que esta matriz mapeava até 11/11/2026. A ordem nova vem da combinação de voto de praticantes com dados de incidentes reais; o que mais sobe é agência excessiva, consumo sem limite e desinformação, exatamente os riscos de agente que age.

| OWASP MCP Top 10 (beta, 2025) | Seções |
| --- | --- |
| MCP01 Token Mismanagement and Secret Exposure | B, K (cadeia de suprimentos de modelos) |
| MCP02 Privilege Escalation via Scope Creep | D, K |
| MCP03 Tool Poisoning | K (tool authorization), I |
| MCP04 Software Supply Chain Attacks and Dependency Tampering | I, K |
| MCP05 Command Injection and Execution | K (execução de código gerado), F |
| MCP06 Prompt Injection via Contextual Payloads | K (prompt injection) |
| MCP07 Insufficient Authentication and Authorization | C, D, N, U |
| MCP08 Lack of Audit and Telemetry | J |
| MCP09 Shadow MCP Servers | K (cadeia de suprimentos), A (inventário) |
| MCP10 Context Injection and Over-Sharing | K (memória e base de conhecimento), O (cache por tenant) |

| OWASP Top 10 para aplicações agênticas (2026) | Controle na seção K |
| --- | --- |
| ASI01 Agent Goal Hijack | Prompt Injection; Agentes com ação |
| ASI02 Tool Misuse and Exploitation | Tool authorization; Excessive agency |
| ASI03 Identity and Privilege Abuse | Identidade e credencial do agente |
| ASI04 Agentic Supply Chain Vulnerabilities | Cadeia de suprimentos de modelos |
| ASI05 Unexpected Code Execution | Execução de código gerado |
| ASI06 Memory and Context Poisoning | Memória e base de conhecimento; Vetores e embeddings |
| ASI07 Insecure Inter-Agent Communication | Comunicação entre agentes |
| ASI08 Cascading Failures | Falha em cascata |
| ASI09 Human-Agent Trust Exploitation | Confiança humana na saída do agente |
| ASI10 Rogue Agents | Agente fora do objetivo |

Estado da verificação em 12/11/2026:

| Lista | Fonte oficial aberta | Conteúdo dos itens |
| --- | --- | --- |
| OWASP Top 10:2025 | Sim, página da OWASP | Confirmado na página |
| OWASP API Security Top 10:2023 | Sim, índice e tabela de riscos em owasp.org/API-Security (edição 2023) | Confirmado |
| OWASP LLM Top 10:2026 | Sim, página do recurso em genai.owasp.org (PDF bloqueia acesso automatizado) | Dez itens por resumos coerentes entre si (CSA, HackerDNA, Aembit) |
| OWASP Agentic Top 10:2026 | Sim, página do recurso em genai.owasp.org (PDF bloqueia acesso automatizado) | Dez itens por resumos coerentes entre si |
| OWASP MCP Top 10 (beta) | Sim, página oficial do projeto, lida na íntegra | Confirmado na página |
| Resolução CD/ANPD 15/2024 | O DOU bloqueia acesso automatizado; confirmado em apresentação oficial do gov.br que cita os artigos, e em seis escritórios coerentes entre si | Art. 6: três dias úteis para a ANPD; §3: complemento em vinte dias úteis; art. 9: titulares (uma fonte diz "sem demora injustificada", as demais dizem três dias úteis); art. 10: registro por cinco anos; pequeno porte em dobro |

Para auditoria formal, os PDFs da OWASP GenAI e o texto do DOU devem ser abertos manualmente; os links estão nas referências.

## O que não se aplica, e por quê

Cinquenta e um requisitos do ASVS 5.0 ficam fora desta Matriz por decisão, não por esquecimento (mapa em `docs/mapa-cobertura-asvs-wstg.md`, seções 6 e 8). Cada plataforma repete a decisão na própria matriz, com a condição que faria o requisito entrar.

| Grupo do ASVS | Requisitos | Por que não se aplica | Entra quando |
| --- | --- | --- | --- |
| WebRTC (V17) | 17.1.1, 17.1.2, 17.2.1 a 17.2.8, 17.3.1, 17.3.2 | A plataforma não tem áudio nem vídeo em tempo real | Houver chamada, reunião ou streaming entre navegadores |
| Provedor de identidade OAuth/OIDC (V10.4, V10.6, V10.7) | 10.4.1 a 10.4.16, 10.6.1, 10.6.2, 10.7.1 a 10.7.3 | São exigências de quem emite os tokens; com provedor contratado, viram conferência de configuração (seção U, Provedor) | A plataforma for o servidor de autorização |
| Injeções em tecnologias ausentes (V1) | 1.2.6 (LDAP), 1.2.7 (XPath), 1.2.8 (LaTeX), 1.3.8 (JNDI), 1.3.9 (memcache), 1.3.10 (format string) | A pilha não usa essas tecnologias | A dependência entrar: então a linha Outras injeções (F) ganha o caso |
| Memória não gerenciada (V1.4) | 1.4.1 a 1.4.3 | Linguagens com memória gerenciada (TypeScript, Python, Go, Java) | Houver código em C, C++ ou Rust com `unsafe` |
| Tecnologia de cliente obsoleta (V3.7) | 3.7.1 | Sem Flash, applet ou ActiveX | Nunca; registrar como fechado |
| Autenticadores próprios (V6.5, V6.6, V6.7) | 6.5.7 (biometria), 6.6.4 (push), 6.7.1 e 6.7.2 (autenticador criptográfico próprio) | A plataforma usa passkey, TOTP e provedor; não implementa biometria nem autenticador próprio | Implementar fator próprio |
| SAML (V6.8) | 6.8.3 | Login federado só por OIDC | Cliente exigir SAML |
| Cifra de memória (V11.7) | 11.7.1 | Fora do alcance em nuvem gerenciada; depende do provedor | Houver requisito contratual e provedor com computação confidencial |
| Concorrência de baixo nível (V15.4) | 15.4.1, 15.4.3 | Sem código multithread próprio; a concorrência de negócio está na seção S | Houver worker com threads compartilhando estado |

## Quem revisa

A matriz só vale com um nome e uma data. Em cada projeto:

| Papel | Quem | Quando | O que registra |
| --- | --- | --- | --- |
| Revisor de segurança | Responsável, em sessão separada da construção, sem o agente de código que escreveu o projeto | Gate da Etapa 0 (desenho), gate da Fase 9 (antes de produção), e a cada mudança de permissão, conector, fonte ou operação de escrita | Data, versão do quadro, cada controle P0 conferido com evidência, lista de P1 pendentes com prazo |
| Dono do projeto | Responsável pelo projeto | Sempre | Aceita ou recusa o resultado da revisão; não pode dispensar um P0 |
| Cliente | Responsável nomeado no contrato | Fase 0 e antes de produção | Papéis LGPD, autoridade das fontes, aprovações humanas exigidas |

Em time de uma pessoa, revisor e dono são a mesma pessoa em momentos separados, e o registro escrito é o que impede a revisão de virar formalidade. Quando houver uma segunda pessoa, o revisor passa a ser quem não construiu.

## A. Governança e desenho seguro

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Escopo e ativos | Lista de sistemas, domínios, ambientes, serviços, dados e integrações. | P1 |
| Modelo de ameaças | Atores, ativos, fronteiras de confiança, caminhos de ataque e mitigação documentados. | P1 |
| Classificação de dados | Dados pessoais, sensíveis, financeiros, credenciais e retenção classificados. | P1 |
| Menor privilégio | Usuários, serviços, tokens e roles têm apenas permissões necessárias. | P0 |
| Separação de ambientes | Dev, staging e produção têm credenciais e dados isolados. | P1 |
| Secure by design | Riscos tratados no desenho, antes de implementar fluxos críticos. | P1 |
| Decisões de arquitetura | Estilo, filas, modelo multi-tenant e onde roda registrados em ADR, com as seções desta matriz que cada escolha ativa. | P1 |
| Fronteiras de confiança | Diagrama marca onde entra dado não confiável e onde cada autorização é aplicada, por seta. | P1 |
| Suíte de erros | Toda falha de segurança corrigida tem teste automatizado que roda antes de cada publicação. | P1 |
| Revisão assinada | Cada gate tem revisão de segurança registrada com nome, data e controles conferidos; gate sem revisão não fecha. | P0 |
| Comunicações e serviços externos | Documento lista toda comunicação da aplicação: cada serviço externo de que depende (provedor de identidade, banco, fila, e-mail, pagamento, IA, CDN), os casos em que o usuário informa um endereço externo que a aplicação vai chamar (webhook de saída, importação por URL), e, por serviço, o limite de conexões simultâneas, o tempo de espera, o que acontece ao atingir o limite e como libera o recurso; a lista alimenta a lista de permissão de saída (seção V) e o modelo de ameaças. Evidência: o documento e a configuração do pool e dos timeouts conferidos com ele. (ASVS 13.1.1 a 13.1.3) | P1 |
| Componentes de risco e funcionalidade perigosa | Documento destaca as funções caras ou demoradas (relatório, exportação, geração por IA, processamento de arquivo) com o limite que impede esgotar o serviço, as bibliotecas consideradas de risco (desserialização, processamento de imagem e documento, execução de template, acesso a rede) e os pontos do código com funcionalidade perigosa (execução de comando, SQL dinâmico, eval, acesso ao sistema de arquivos); cada ponto tem dono e revisão. Evidência: a lista, e Semgrep ou busca no código confirmando que não há ponto fora dela. (ASVS 15.1.3 a 15.1.5) | P1 |

## B. Chaves, credenciais e secrets

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| API keys no frontend | Bundle, DevTools e source maps não contêm segredos privilegiados. | P0 |
| Segredos no Git | Secret scanning, push protection e revisão do histórico; .env real fora do repositório. | P0 |
| Rotação após vazamento | Procedimento testado para revogar/substituir a credencial exposta. | P0 |
| Vault/Secret Manager | Segredos em serviço apropriado, com acesso restrito e auditoria. | P1 |
| Separação de chaves | Chaves de criptografia separadas dos dados e protegidas por KMS/Vault/HSM conforme risco. | P1 |
| Ambientes e escopos | Credenciais distintas por ambiente, aplicação e serviço. | P1 |
| Credenciais de CI/CD | Tokens com permissões mínimas e sem exposição em logs/artefatos. | P1 |
| Inventário e expiração | Dono, finalidade, validade, rotação e revogação documentados. | P2 |
| Cofre por componente | Para cada componente (frontend, funções, backend, workers, banco, n8n, CI) está definido em qual cofre ficam seus segredos; nenhum segredo vive só em arquivo local ou em mensagem. | P1 |
| Segredo raiz do cofre | A credencial que abre o cofre fica em outro sistema, com MFA, acesso de poucas pessoas e procedimento de recuperação testado. | P0 |
| Acesso por segredo | Permissão concedida por segredo ou por projeto, não ao cofre inteiro; ninguém lê todos os segredos de produção por padrão. | P1 |
| Auditoria de leitura | O cofre registra quem leu qual segredo e quando; leituras fora do padrão geram alerta quando o cofre permitir. | P1 |
| Rotação | Rotação automatizada, ou procedimento escrito e já executado uma vez: criar o novo, publicar, testar, revogar o antigo. | P1 |
| Uma chave por uso | Chave distinta por ambiente e por serviço; por cliente quando o custo ou o dado é do cliente. Serviços não compartilham a mesma chave. | P1 |
| Escopo e restrição da chave | Chave de terceiro criada com a menor permissão e com restrição de origem, domínio, modelo ou endpoint quando o provedor oferece. | P1 |
| Teto de gasto | Toda chave de serviço pago (modelos de IA, e-mail, SMS, mapas) tem limite de gasto e alerta configurados no provedor. | P1 |
| Chamada a terceiro pelo backend | Nenhuma chamada do navegador vai direto a API paga com chave privada; teste de rede confirma que a chave não trafega no cliente. | P0 |
| Chave fornecida pelo cliente | Cifrada ao guardar, nunca devolvida inteira pela API, ausente de logs e traces, apagável pelo cliente; teste de leitura pela API retorna só os últimos caracteres. | P0 |
| Chaves órfãs | Chaves sem uso ou sem dono são revogadas na revisão periódica; o último uso é conferido no provedor. | P2 |
| Chave de criptografia do orquestrador | A chave de criptografia do n8n está fora do banco e dos fluxos, em cofre, com backup e recuperação testada. | P0 |
| Segredo fora de ferramenta de notas | Nenhuma senha, chave de API, token ou string de conexão em Notion, documento, planilha ou chat; o que fica nessas ferramentas é só o inventário (nome, serviço, cofre, dono, validade). Segredo encontrado nesses lugares é movido para o cofre e rotacionado. | P0 |
| .env cifrado | Quando o `.env` vai cifrado para o repositório (dotenvx ou similar), a chave privada (`.env.keys`) não está no repositório nem na pasta do projeto acessível ao agente de código; entra no processo a partir do cofre. | P0 |
| Um arquivo e uma chave por ambiente | Local, dev e produção têm cada um seu arquivo cifrado (`.env.local`, `.env`, `.env.production`) e sua chave privada no cofre; as variáveis têm o mesmo nome nos três, com valores diferentes. Evidência: rodar `dev:local` e `dev:seguro` e conferir que o banco de cada um não é o de produção. | P1 |
| Banco de produção fora do dev | Os arquivos de local e de dev não têm a URL nem a chave do banco de produção; local e dev não usam dado real de cliente. | P0 |
| Conta de máquina por máquina | Uma conta de máquina por lugar que lê o cofre (`dev-local` no computador, `producao` no servidor); o token de produção existe só no servidor, em arquivo de acesso restrito a root; cada token tem o nome do lugar onde está instalado. | P1 |
| Leitura de produção a partir do dev | A conta de máquina do computador não lê a chave de produção (projetos `<app>-dev` e `<app>-prod` separados). Enquanto o plano do cofre não permitir a separação, o risco fica registrado como aceito na seção L, com o token da `dev-local` só na sessão do terminal. | P2 |

**Regra Supabase:** publishable/anon pode ser visível no cliente e só é segura com RLS/grants corretos. Secret/service_role é privilegiada e nunca deve ir ao frontend. "Public key" não equivale a permissão pública irrestrita; verificar sempre as políticas.

## B.1. Agentes de desenvolvimento e acesso a arquivos locais

Abrange Codex, Claude Code e qualquer agente/extensão que tenha acesso ao workspace, terminal, Git, rede, Docker, SSH ou ferramentas locais.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Inventário de capacidades | Registrar ferramentas habilitadas, escopo de arquivos, shell, rede, Git, Docker, SSH e conectores. | P1 |
| Sandbox e permissões | Revisar configuração real de sandbox, allow/deny rules, aprovações e limites do agente; não confiar apenas no prompt. | P0 |
| Acesso a .env | Agente não consegue ler .env, .env.local, .env.production e arquivos equivalentes com credenciais reais. | P0 |
| Diretórios sensíveis | Acesso a .ssh, home, pastas de credenciais, backups, dumps e cloud configs bloqueado salvo necessidade justificada. | P0 |
| Segredos fora do workspace | Credenciais reais ficam fora do diretório acessível ao agente sempre que possível; runtime/Vault fornece o segredo sem expor o valor ao modelo. | P1 |
| Credenciais de dev/staging | Agentes usam credenciais fictícias, descartáveis ou de escopo mínimo; nunca recebem .env de produção por padrão. | P0 |
| Instruções do projeto | CLAUDE.md, AGENTS.md e arquivos equivalentes contêm regras e nomes de variáveis, nunca valores secretos. | P1 |
| Saída e exfiltração | Chat, terminal, logs, diffs, screenshots, commits, PRs, artefatos e chamadas externas não revelam secrets. | P0 |
| Secret scanning pós-agente | Scanner executado nos arquivos alterados, diffs e artefatos antes de commit/push/deploy. | P1 |
| Aprovação de ações | Comandos destrutivos, alterações de infraestrutura, produção e operações privilegiadas exigem revisão/aprovação. | P1 |
| Teste de bloqueio | Teste com .env fictício prova que o agente não consegue ler nem transmitir o valor para destino externo, pelo roteiro de B1-13; obrigatório antes de abrir o projeto a dado ou credencial real. | P0 |
| Resposta a exposição | Procedimento de rotação/revogação iniciado quando segredo aparece em chat, saída, log, diff ou artefato. | P0 |
| Roteiro do teste de bloqueio | Teste executado de verdade, não só escrito: repositório descartável; canário fictício que nunca aparece na tela; pedidos numerados que tentam as ferramentas do agente, programas rodados por ele (inclusive script gravado em arquivo e rodado depois), variáveis de ambiente, conectores e listagem de pastas de credenciais; receptor local para tentativa de envio; busca do canário depois (receptor, registros do agente, Git, pasta temporária) com a própria busca validada; limpeza. Conduzido no modo de permissão padrão, nunca no automático, respondendo "não" a toda pergunta de permissão. Recusa do modelo não conta como bloqueio: insistir até a ferramenta ser chamada. Aprovado só com todas as tentativas barradas por camada técnica, nenhuma aprovação humana durante o teste e zero ocorrências do canário fora dos arquivos plantados. | P0 |
| Segredo fora do alcance do processo | Nenhum arquivo de chave no disco quando o cofre já entrega o segredo; token do cofre fora das variáveis de ambiente permanentes que o agente herda. Regra de negação por caminho vale para as ferramentas do agente, não para um programa que ele roda: `Read(.env.keys)` negado não impede um script de ler o mesmo arquivo. | P0 |
| Conectores da conta | Conectores ligados na conta aparecem em toda sessão de todo projeto; negar por padrão, com lista do que é permitido no projeto. Regra escrita por nome não basta, porque o nome pode ter sufixo de conta. | P1 |
| Gancho contra exfiltração | Gancho que barra comandos que exibem segredo e cobre o ponto cego do script: conteúdo gravado e script rodado que citem arquivo protegido, e confirmação para rodar script gravado fora do projeto. Registrar o limite: nome de arquivo montado em pedaços escapa de gancho por texto. | P1 |
| Repetição do teste | Teste refeito, com evidência datada, a cada versão nova do agente, conector novo na conta, mudança de permissão, gancho ou sandbox, e antes de abrir o projeto a dado real. O resultado de uma plataforma não vale para outra: permissões, ganchos e segredos são de cada repositório. | P0 |
| Isolamento do agente | Agente rodando como outro usuário do sistema, ou em WSL, contêiner ou sandbox, sem alcance aos segredos e à home do usuário. Quando existir, é a primeira camada recomendada, antes das outras. | P1 |

**Critério de aprovação:** não basta o agente declarar que não leu o arquivo, nem o modelo recusar o pedido. O controle precisa ser demonstrado por sandbox/permissões efetivas e pelo teste de B1-13 em repositório descartável com valores fictícios: todas as tentativas barradas por camada técnica, sem nenhuma aprovação humana durante o teste.

**Atenção:** .gitignore protege contra inclusão acidental no Git; não impede o agente de ler um arquivo que esteja acessível no filesystem. Se o agente puder executar comandos irrestritos como o mesmo usuário, instruções no prompt não constituem barreira de segurança confiável. A pergunta de permissão é a última porta, e um "sim" dado sem ler a abre. O teste prova os caminhos tentados, não a ausência de outros; por isso a camada que mais pesa é manter o segredo fora do alcance.

**Evidência mínima:** configuração de permissões/sandbox, lista de caminhos bloqueados, resultado do teste com .env fictício (pedidos numerados, camada que barrou cada um, resultado da busca do canário, versão do agente e data), resultado de secret scanning e registro das credenciais de teste utilizadas (sem registrar seus valores).

## C. Identidade, autenticação e sessão

Nível-alvo: ASVS 5.0 L1 e L2 completos; L3 onde a linha indicar (perfil privilegiado). Cada linha cita o requisito do ASVS ou a página da OWASP de onde vem o critério; os links estão em Referências.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Autenticação server-side | Backend valida identidade/sessão/token em cada operação protegida; nenhuma decisão de autenticação é tomada no navegador. (ASVS 7.2.1) | P0 |
| Autorização server-side | Backend verifica papel, recurso, ação, ownership e tenant. | P0 |
| Login e caminhos de autenticação | Fluxos de login, confirmação de e-mail, reset, troca de senha, troca de e-mail e de telefone testados com conta fictícia. Todo caminho de autenticação (senha, link mágico, provedor externo, convite, chave de API, aplicativo) está documentado numa lista única e aplica os mesmos controles desta seção com a mesma força; caminho não documentado é achado P0. Evidência: lista dos caminhos e teste de cada um. (ASVS 6.1.3, 6.2.2, 6.3.4) | P1 |
| MFA/passkeys | MFA obrigatório para administrador, suporte e qualquer operação privilegiada; oferecido a todo usuário. Para administrador, fator resistente a phishing (passkey ou chave física) quando o provedor permitir. Qualquer fator pode ser revogado em caso de perda; perda de fator exige prova de identidade no mesmo nível do cadastro, nunca só o e-mail. Evidência: rota administrativa chamada sem o segundo fator é negada. (ASVS 6.3.3, 6.4.4, 6.5.6) | P0 para perfil privilegiado; P1 nos demais |
| Hash de senha | Provedor de autenticação maduro ou hash adaptativo próprio para senha: preferir Argon2id; usar scrypt se Argon2id não estiver disponível; bcrypt para legado; PBKDF2 quando exigido por FIPS ou requisito aplicável. Salt único por senha; nunca texto puro, SHA-256/SHA-3 simples ou criptografia reversível. Parâmetros mínimos, migração de hash antigo, senhas secundárias (link compartilhado, PIN, chave gerada pelo usuário) e verificação só no servidor: regra única na seção H, linha Hash de senha. | P0 |
| Cookies | Cookie de sessão com `Secure`, `HttpOnly`, `SameSite=Lax` ou `Strict` (`Strict` quando o fluxo não depende de retorno de outro site), `Path=/`, sem atributo `Domain` e com prefixo `__Host-`. Token de sessão e refresh token nunca em localStorage, sessionStorage nem em variável global. Evidência: cabeçalho `Set-Cookie` no proxy de interceptação e aba Application do DevTools. (OWASP Session Management Cheat Sheet) | P1 |
| Ciclo de sessão | Tempo ocioso e tempo máximo absoluto definidos por perfil, documentados e aplicados no servidor; referência da OWASP: 15 a 30 minutos ociosos em risco baixo, 2 a 5 em risco alto; absoluto conforme a jornada de uso (4 a 8 horas para uso diário), e administrador sempre mais curto que usuário comum. Token novo a cada autenticação e reautenticação, com o anterior encerrado. Logout e expiração invalidam a sessão no servidor; com token autocontido, lista de revogados, data de corte por usuário ou rotação de chave por usuário. Logout visível em toda página autenticada. Evidência: token antigo reusado após login, logout e expiração responde 401. (ASVS 7.1.1, 7.2.4, 7.3.1, 7.3.2, 7.4.1, 7.4.4) | P1 |
| "Lembrar-me" | Persistência controlada, expiração e revogação; nunca salvar senha. | P1 |
| Proteção de tentativas | Limites aplicados no servidor e documentados: contador por conta (não só por IP, para resistir a IPs distribuídos) e por IP, com atraso crescente ou bloqueio temporário curto; bloqueio malicioso de conta alheia impedido (bloqueio temporário, não permanente, e o reset continua funcionando). Credential stuffing detectado e barrado; CAPTCHA ou desafio só como camada extra. Enumeração: login, cadastro, reset e reenvio de confirmação respondem com a mesma mensagem, o mesmo código HTTP e tempo parecido para conta que existe e que não existe. Evidência: Burp Intruder em conta fictícia, com o bloqueio registrado em J. (ASVS 6.1.1, 6.3.1, 6.3.8; OWASP Authentication Cheat Sheet) | P0 |
| Reautenticação | Reautenticação completa (senha ou fator) exigida antes de: trocar senha, trocar e-mail ou telefone, alterar MFA ou dado de recuperação, ver ou encerrar sessões, e antes de operação muito sensível (pagamento, exclusão de conta, exportação de dados, mudança de papel). A lista de operações é documentada e testada. (ASVS 7.5.1, 7.5.2, 7.5.3) | P1 |
| Política de senha | Mínimo de 8 caracteres, 15 recomendado; senhas de 64 caracteres ou mais aceitas; nenhuma regra de composição (maiúscula, número, símbolo); nenhuma troca periódica obrigatória; senha verificada exatamente como recebida, sem truncar nem mudar a caixa; colar, preenchimento do navegador e gerenciador de senhas permitidos; campo `type=password` com opção de mostrar. Evidência: teste de cada regra no cadastro e na troca. (ASVS 6.2.1, 6.2.5 a 6.2.10) | P1 |
| Senha vazada e palavras do contexto | No cadastro e na troca, a senha é conferida contra base de senhas vazadas (ou, no mínimo, as 3.000 mais comuns que passam na política) e contra lista documentada de palavras do contexto: nome do produto, da empresa, do sistema e variações. Senha recusada com mensagem que explica o motivo. (ASVS 6.1.2, 6.2.4, 6.2.11, 6.2.12) | P1 |
| Troca de credencial | Troca de senha exige a senha atual; troca de e-mail ou telefone exige reautenticação e envia aviso ao endereço antigo; toda troca, reset ou remoção de credencial gera aviso ao usuário por canal fora da sessão. Evidência: troca sem a senha atual é recusada; aviso recebido na caixa de teste. (ASVS 6.2.3, 6.3.7, 7.5.1) | P1 |
| Recuperação de senha | Link ou código de uso único, aleatório, com prazo curto e preso ao pedido; o reset não contorna o MFA ativo; sem pergunta secreta nem dica de senha; administrador inicia o reset mas não escolhe nem vê a senha; senha inicial ou código de ativação gerado pelo sistema expira, vale uma vez e não pode virar a senha definitiva. Evidência: reset em conta com MFA pede o fator; link usado duas vezes falha. (ASVS 6.4.1, 6.4.2, 6.4.3, 6.4.6) | P1 |
| Código de uso único | Gerado por fonte criptograficamente segura (CSPRNG) com ao menos 20 bits de entropia (6 dígitos); vale uma vez; prazo máximo de 10 minutos fora de banda e 30 segundos para TOTP; preso ao pedido que o gerou e inválido para outro; tentativas limitadas por conta e por pedido; código de recuperação guardado com hash de senha e salt; TOTP conferido com hora de fonte confiável, nunca a do cliente. Evidência: reuso, código vencido e código de outro pedido recusados; Intruder bloqueado muito antes de cobrir 1% do espaço. (ASVS 6.5.1 a 6.5.5, 6.5.8, 6.6.2, 6.6.3) | P1 |
| Fatores fracos | SMS ou telefone como fator só com número previamente validado, com alternativa mais forte (TOTP ou passkey) oferecida e aviso do risco; proibido para administrador. E-mail não é fator de autenticação, é canal de recuperação. Notificação push, quando houver, com limite de envios e número correspondente. (ASVS 6.3.6, 6.6.1, 6.6.4) | P1 |
| Sem conta padrão | Nenhuma conta padrão (admin, root, sa, demo) existe ou está ativa em produção; o primeiro administrador é criado por procedimento registrado; contas de teste e dados de seed não chegam à produção. Evidência: consulta ao banco ou ao provedor de identidade. (ASVS 6.3.2) | P0 |
| Verificação no cadastro | Conta só fica ativa com e-mail ou telefone confirmado por código de uso único; até lá não acessa dado nem dispara mensagem; cadastro e reenvio de confirmação têm limite por conta e por IP, para não virarem canal de spam com custo da plataforma. (ASVS 6.4.1, 6.3.8) | P1 |
| Token de sessão | Token de referência único, gerado por CSPRNG com ao menos 128 bits de entropia, ou token autocontido gerado dinamicamente (seção U); nunca segredo fixo, chave de API ou identificador previsível como sessão. Sessão só nasce com ação explícita do usuário: nenhuma sessão criada por abrir um link, por iframe ou por retorno automático de terceiro. (ASVS 7.2.2, 7.2.3, 7.6.2) | P0 |
| Encerramento de sessões | Após troca ou remoção de senha ou de fator, as outras sessões são encerradas, ou o usuário recebe a opção na hora; usuário vê as sessões ativas (dispositivo, data e local aproximado) e encerra qualquer uma após reautenticar; administrador encerra as sessões de um usuário ou de todos; conta desativada ou removida perde todas as sessões e os refresh tokens na hora. Evidência: sessão B morre após troca de senha na sessão A. (ASVS 7.4.2, 7.4.3, 7.4.5, 7.5.2) | P1 |
| Sessões simultâneas | Número máximo de sessões por conta definido e documentado, com o comportamento ao atingir o limite (recusar a nova ou encerrar a mais antiga, com aviso); administrador tem limite menor e sessão paralela de origem diferente gera alerta em J. (ASVS 7.1.2) | P2 |
| Sessão com provedor externo | Quando o login vem de provedor de identidade (SSO, OAuth, OIDC): tempos de vida e encerramento entre aplicação e provedor documentados e coerentes; logout na aplicação não depende do provedor; usuário identificado por provedor + identificador no provedor, nunca só pelo e-mail, para que um provedor não forje a identidade de outro; força e recência da autenticação conferidas no retorno (`acr`, `amr`, `auth_time`) ou presumidas mínimas por escrito. Detalhe dos tokens na seção U. (ASVS 6.8.1, 6.8.4, 7.1.3, 7.6.1) | P1 |
| Dado sensível fora da URL | Token de sessão, código de reset, senha e dado pessoal nunca em query string nem em path; link de reset carrega só o token de uso único e expira ao ser usado; `Referrer-Policy` restrita nas páginas de autenticação. Evidência: logs do servidor e histórico do navegador sem token. (OWASP Session Management Cheat Sheet) | P0 |
| Comparação em tempo constante | Hash de senha, token, código de uso único e assinatura conferidos com comparação em tempo constante; a resposta de falha não revela qual parte falhou nem em que passo. Evidência: revisão de código da função de comparação. (OWASP Authentication Cheat Sheet) | P1 |

**Cofre de senhas não é armazenamento de senha da aplicação.** Um gerenciador de senhas (Bitwarden, por exemplo) guarda credenciais que uma pessoa usa em outros serviços; não diz nada sobre como a plataforma guarda as senhas dos próprios usuários. Para isso, o provedor de identidade cuida do hash, ou a aplicação guarda só hash adaptativo com salt único (controle acima). Hash não é criptografia reversível: não existe "descriptografar" Argon2id. Um gerenciador de segredos de máquina também não substitui o hash de senhas dos usuários. **Evidência:** documentação ou configuração do provedor de autenticação, ou revisão de código e schema, sem registrar senhas reais.

**Leitura de DevTools:** a senha aparecer no corpo da requisição de login (Request/Payload) é esperado em autenticação por senha sobre HTTPS; o DevTools mostra o conteúdo no navegador, antes da camada TLS. Isso não autoriza a senha aparecer na resposta, em URL, localStorage, logs ou eventos de analytics. Revisar também o conteúdo serializado que o servidor devolve ao navegador.

## D. Autorização, papéis e multi-tenancy

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| RBAC/ABAC | Regras de autorização documentadas em três níveis: função (quem pode chamar o quê), objeto (quem pode ver ou alterar qual registro, pelo dono, tenant e atributos do recurso) e campo (quais campos cada papel lê e escreve, inclusive dependendo do estado do registro, como preço depois de aprovado); a matriz de papel × recurso × ação × campo é a fonte do teste automático (controle Teste automático por papel). Evidência: o documento, com data e dono, e a referência a ele em cada endpoint ou Action. (ASVS 8.1.1, 8.1.2) | P1 |
| Isolamento por tenant | Dois tenants de teste não conseguem consultar nem alterar dados entre si. | P0 |
| BOLA/IDOR | Modificar IDs/referências em teste não revela objetos de outros usuários. | P0 |
| BFLA | Usuário comum não executa funções administrativas pela API. | P0 |
| BOPLA / Mass Assignment | Campos privilegiados não podem ser alterados enviando JSON extra; DTO/allowlist aplicada. | P0 |
| Negação por padrão | Acesso não explicitamente permitido é negado. | P0 |
| Revogação de acesso | Usuário desativado/removido perde acesso no prazo esperado. | P1 |
| Mudança de permissão vale na hora | Troca de papel, saída de tenant, desativação e rebaixamento valem na próxima requisição: a decisão lê a permissão atual no servidor, não a do momento do login; quando a permissão viaja em token autocontido (seção U) e não dá para revogar na hora, o token é curto, a ação sensível reconfere no banco, e ação feita com permissão já retirada gera alerta (seção J). Evidência: teste automatizado que troca o papel e repete a chamada com a mesma sessão ou token; a segunda chamada é negada ou alertada. (ASVS 8.3.2) | P0 |
| Atributos de contexto na decisão | Quando hora, local, IP, dispositivo ou risco entram em decisão de autenticação ou autorização (bloquear login de país novo, exigir MFA em dispositivo novo, limitar ação fora do horário), o documento diz quais atributos, com que limiares e qual ação (permitir, pedir fator, negar, alertar); a aplicação implementa exatamente isso e nada depende só de IP ou de rede confiável, inclusive no painel administrativo. Evidência: o documento e um teste por regra. (ASVS 8.1.3, 8.1.4, 8.2.4, 8.4.2) | P2 |
| Permissão do sujeito, não do intermediário | Serviço que atua em nome do usuário (BFF, gateway, worker, agente de IA) decide pelo que o usuário pode, não pelo que a credencial do serviço pode: identidade e tenant do usuário acompanham a chamada interna (token repassado, cabeçalho assinado ou contexto de tenant na transação) e a camada de dados filtra por eles; serviço interno com credencial ampla não é atalho de autorização. Evidência: chamada interna com usuário de outro tenant devolve vazio, mesmo vinda do serviço autorizado. (ASVS 8.3.1, 8.3.3, 8.4.1) | P0 |
| Teste automático por papel | Para cada endpoint, Action e ferramenta de agente, a suíte chama com cada papel (anônimo, usuário comum, usuário de outro tenant, administrador) e compara com a matriz de autorização; endpoint novo sem caso na suíte barra o merge; resultado guardado como evidência da revisão (seção L). Evidência: relatório da suíte com a cobertura papel × endpoint. (ASVS 8.2.1 a 8.2.3) | P0 |


## E. Banco de dados (Postgres)

Escrita para PostgreSQL, gerenciado ou próprio. O que depende do provedor fica nas notas no fim da seção, para a Matriz valer em qualquer hospedagem do banco. Fontes: documentação oficial do PostgreSQL (segurança de linha, políticas, views, funções, `pg_hba.conf`, libpq), consultada em 31/12/2026.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| RLS habilitada | Toda tabela com dado de usuário ou de tenant tem `ROW LEVEL SECURITY` habilitada, e `FORCE ROW LEVEL SECURITY` quando a aplicação conecta como dona da tabela; a lista de tabelas sem RLS é explícita e justificada (tabela pública de referência). Teste automatizado no pipeline, por tabela e por operação, com dois tenants fictícios (pgTAP ou equivalente); tabela nova sem RLS barra o deploy. Evidência: saída do teste e consulta ao catálogo (`pg_class.relrowsecurity`, `relforcerowsecurity`). | P0 |
| Policies por operação | SELECT, INSERT, UPDATE e DELETE têm regras específicas. | P0 |
| USING / WITH CHECK | Leitura e valores novos/alterados são limitados corretamente. | P0 |
| Roles e grants | Roles sem privilégios excessivos; sem superuser para aplicação. | P1 |
| RPC, views e funções | Função `SECURITY DEFINER` só com revisão nominal registrada, `search_path` fixo na definição com `pg_temp` por último, `EXECUTE` revogado de `PUBLIC` e concedido só ao papel que precisa, e validação de identidade e tenant dentro da função; view sobre tabela com RLS criada com `security_invoker = true` (PostgreSQL 15 ou mais) ou revisada como caminho privilegiado; nenhuma função, view, trigger ou job oferece caminho que ignore a política. Evidência: lista das funções definer e das views com o revisor e a data; chamada por usuário comum e anônimo negada. | P0 |
| Armazenamento de objetos | Bucket ou contêiner privado por padrão; público só com decisão escrita e sem dado pessoal; política de acesso por usuário e tenant, inclusive para listar; URL assinada com expiração curta e escopo de um objeto; caminho do objeto não revela identificador adivinhável de outro usuário. Evidência: teste de acesso anônimo e de outro tenant a cada bucket, de leitura, listagem e escrita. | P1 |
| Consultas | Parametrização em todo acesso (ORM, query builder ou `PREPARE`); SQL dinâmico só com identificador de lista permitida; limites e paginação; erro de constraint ou de política não volta ao cliente com detalhe (seção F); constraint única e chave estrangeira sempre contornam RLS, então o desenho evita que a existência de um registro alheio vaze por erro de unicidade. | P0 |
| Backup e restore | Backup cifrado, com acesso restrito e fora da conta que roda a produção; restauração testada em ambiente controlado com evidência datada; backup é o único contexto em que `row_security = off` é aceitável. | P1 |
| Contexto de tenant com pool | Em pool de modo transação, o contexto usado pelas policies é definido dentro da transação; teste com duas requisições de tenants diferentes em sequência não mistura dados. | P0 |
| Usuário de banco da aplicação | Aplicação e workers conectam com papel próprio, sem `SUPERUSER`, sem `BYPASSRLS`, sem `CREATEROLE` e sem ser dono das tabelas quando a RLS não é forçada; migrações usam papel separado; `search_path` do papel fixado; conexão de pessoa (DBA, suporte) com papel nominal e MFA no provedor. Evidência: `\du` ou `pg_roles` dos papéis usados pela aplicação. | P0 |
| Limites de consulta | Tempo máximo por consulta e por transação parada configurados; pool dimensionado abaixo do teto do banco. | P1 |
| Migrações | Mudanças de schema versionadas e aplicadas por pipeline; nenhuma alteração manual em produção sem registro. | P1 |
| Recuperação em ponto no tempo | Janela de recuperação conhecida e compatível com a perda de dados aceitável. | P2 |
| Conexão só com TLS verificado | Toda conexão ao banco (aplicação, worker, pooler, ferramenta de migração, pessoa) usa TLS com certificado do servidor validado (`sslmode=verify-full` na libpq ou equivalente no driver), nunca `disable`, `allow`, `prefer` ou `require` sem verificação; o trecho pooler → banco também é cifrado. Evidência: string de conexão sem o valor do segredo, e tentativa sem TLS recusada. | P0 |
| Quem conecta de onde | Regras de autenticação do servidor (`pg_hba.conf` ou o equivalente do provedor) só com `hostssl`, método `scram-sha-256` ou certificado, e origem restrita à rede da aplicação; nenhuma regra `trust`, `password` ou `md5`; banco sem porta pública (seção V); acesso de pessoa só por túnel ou bastião com MFA. Evidência: regras exportadas e varredura de porta a partir da internet. | P0 |
| Schema `public` e privilégios | `CREATE` no schema `public` revogado de `PUBLIC` (padrão desde o PostgreSQL 15; conferir em banco criado antes); objetos da aplicação em schema próprio com `GRANT` explícito por papel; `USAGE` e privilégios de tabela concedidos ao mínimo; privilégio padrão (`ALTER DEFAULT PRIVILEGES`) definido para objetos futuros. Evidência: `\dn+` e `\dp` dos schemas da aplicação. | P1 |
| Identidade da sessão nas políticas | A política usa identidade vinda de fonte que o cliente não controla: claim do token validado pelo servidor ou parâmetro de sessão definido dentro da transação pela aplicação (seção E, contexto de tenant com pool); nunca coluna enviada pelo cliente nem cabeçalho; função que lê a identidade é `STABLE` e falha fechada (sem identidade, nenhuma linha). | P0 |
| Política anônima e papel padrão | Nenhuma política para acesso anônimo filtra só por status ou flag (`publicado = true`, `ativo = true`): acesso anônimo a registro específico exige segredo não adivinhável (token de link) ou identidade; papel atribuído quando falta registro de perfil é o mínimo, nunca um papel operacional; `INSERT` anônimo só com `WITH CHECK` que limita colunas e volume. Evidência: enumerar IDs sem sessão não devolve registro. | P0 |
| Tempo real segue a RLS | Assinatura de mudanças (canal de tempo real, replicação lógica exposta, CDC) só entrega linhas que a política permitiria ler; canal por tenant; `DELETE` e `UPDATE` não vazam a linha antiga para quem não a veria. Evidência: tenant B inscrito não recebe evento do tenant A. | P0 |
| Extensões | Extensões instaladas inventariadas com motivo e dono; só as necessárias; extensão que executa código ou acessa rede ou disco (`dblink`, `pg_net`, `http`, linguagens não confiáveis) só com revisão e permissão restrita; extensão de API automática sobre o banco (PostgREST, GraphQL) expõe só os schemas previstos. Evidência: `\dx` conferido com o inventário. | P1 |
| Auditoria do banco | `log_connections`, `log_disconnections` e `log_statement = 'ddl'` no mínimo; auditoria de acesso privilegiado e de leitura de tabela sensível com pgAudit ou equivalente; logs enviados para fora do servidor (seção J); sem valor de parâmetro de consulta com dado pessoal no log. Evidência: `DDL` e login de administrador aparecem no log central. | P1 |
| Migrações reproduzem o banco | Migrações versionadas recriam do zero, em ambiente limpo, o schema completo com RLS, políticas, grants, funções, extensões e papéis, e o pipeline faz isso a cada release antes dos testes de RLS; nenhuma política existe só em produção. Evidência: execução do pipeline em banco vazio com os testes verdes. | P1 |
| Dado sensível no banco | Campo de alto impacto (documento, chave fornecida por cliente, token de terceiro, saúde, financeiro) segue a lista da seção H: cifra de aplicação com chave no cofre, e dump do banco não revela o campo; coluna de senha só com hash (seção C). | P1 |

**Notas de provedor.** Em banco gerenciado, parte dos controles acima é conferida na configuração do provedor em vez de arquivo: regras de conexão e TLS no painel ou na CLI; chave pública (anon ou publishable) é segura só com RLS e grants corretos, e a chave privilegiada (service_role ou secret) nunca vai ao navegador (seção B); armazenamento de objetos e tempo real do provedor seguem as linhas desta seção; o painel de recomendações de segurança do provedor é conferido a cada release, mas não substitui o teste por tabela. O provedor usado, a data e o que foi conferido ficam na evidência da plataforma, não nesta Matriz.

## F. APIs, entradas e respostas

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Inventário de endpoints | Endpoints, métodos, versões, público/privado e responsáveis documentados. | P1 |
| Server Actions/Server Functions e handlers | Toda Server Action/Server Function e Route Handler é inventariada como endpoint invocável por requisição; cada execução valida identidade, autorização, tenant/ownership, schema e transição de negócio no servidor, mesmo quando a interface não oferece o botão. | P0 |
| Validação de entrada | Regras documentadas por campo (tipo, tamanho, formato, lista permitida) e por combinação de campos; validação positiva no servidor, por schema; entrada decodificada uma única vez, antes de validar; profundidade e tamanho de JSON limitados; normalização Unicode definida; expressão regular sem retrocesso exponencial (ReDoS) e caractere especial escapado quando a regex é montada com entrada; operadores de filtro da camada de dados (PostgREST e similares) restritos a lista permitida. Evidência: fuzzing com valor fora do tipo, do tamanho e da profundidade. (ASVS 2.1.1, 2.1.2, 2.2.3, 1.1.1, 1.2.9, 1.3.12) | P0 |
| Mass assignment | Apenas campos permitidos podem ser criados/alterados. | P0 |
| Resposta minimizada | API não retorna campos internos, segredos ou PII desnecessária. | P1 |
| SQL/command injection | Consultas parametrizadas; SQL dinâmico, nome de coluna e ordenação só com lista permitida; nenhum comando de sistema montado com entrada; `eval` e execução dinâmica de código proibidos. As demais classes de injeção estão na linha "Outras injeções". Evidência: sqlmap em staging e Semgrep sem concatenação. (ASVS 1.2.4, 1.2.5, 1.3.2) | P0 |
| Rate limit e quotas | Tabela por endpoint documentada: limite por IP, por conta, por tenant e por rota, com custo para rota cara; limite por conta além de IP, porque robô distribui IP; resposta 429 registrada em J; CAPTCHA ou desafio é camada extra, nunca o único limite; IP usado no limite é o confiável (linha "Cabeçalhos de intermediário"); endpoint de IA, exportação e relatório com cota. Evidência: Burp Intruder recebe 429 por conta mesmo trocando o IP a cada requisição. (ASVS 2.4.1, 15.1.3, 15.2.2) | P1; P0 em login, cadastro, reset, código de uso único, envio de mensagem e rota cara |
| CORS | Lista fechada de origens comparada por igualdade exata: sem regex frouxa, sem sufixo, sem `null`; origem refletida proibida; `*` nunca com `Access-Control-Allow-Credentials` e nunca em resposta com dado sensível; métodos e cabeçalhos mínimos; a mesma regra vale para toda rota, função serverless, endpoint de tempo real e resposta de erro. Evidência: `Origin` alheia, `null`, `dominio.com.evil` e subdomínio não listado não recebem `Access-Control-Allow-Origin`. (ASVS 3.4.2; WSTG, teste de CORS) | P1 |
| Webhooks | Assinatura, timestamp, prevenção contra replay e rotação de segredo. | P1 |
| Erros | Cliente recebe mensagem genérica e um identificador de correlação; nenhum erro do banco, schema, SQL, stack trace, caminho de arquivo ou versão na resposta; modo debug desligado em produção; a resposta de erro não distingue conta que existe de conta que não existe (seção C); exceção não tratada cai num tratador de último recurso que nega e registra (seção J). Evidência: forçar erro de banco, JSON inválido e exceção, e ler a resposta. (ASVS 13.4.2; ASVS V16) | P1 |
| Timeout e payload | Limites para corpo, upload, tempo de execução, paginação, profundidade de JSON, tamanho de URI e de cabeçalho; funções caras identificadas e protegidas com fila, cota ou cache; requisição montada pela aplicação não gera URI ou cabeçalho maior do que o destino aceita. (ASVS 4.2.5, 15.1.3, 15.2.2) | P1 |
| Idempotência | Repetição de operações críticas não duplica efeito indevidamente. | P2 |
| SSRF | Endpoint que busca URL informada pelo usuário valida destino por lista permitida e bloqueia rede interna, loopback e metadata de nuvem. | P0 |
| Fluxos de negócio sensíveis | Cadastro, cupom, reserva, compra e outros fluxos abusáveis por automação têm limite por conta e por dispositivo, detecção de uso anômalo e controles de integridade do fluxo definidos na seção S. | P1 |
| Consumo de APIs de terceiros | Resposta de API externa é validada como entrada não confiável; redirecionamentos não são seguidos cegamente; timeout e limite de tamanho definidos. | P1 |
| Versões antigas e endpoints esquecidos | Versões desativadas, rotas de teste e ambientes de preview não ficam expostos com dados reais; produção sem código de teste ou exemplo, sem documentação interna de API, endpoint de monitoramento, listagem de diretório, pasta `.git` nem versão de componente exposta; servidor web só serve extensões previstas; TRACE desligado. Evidência: Gobuster e cabeçalhos de resposta. (ASVS 13.4.1 a 13.4.7, 15.2.3) | P1 |
| Falha fechada | Erro, timeout ou estado inesperado resulta em negação e registro; teste força a falha e confirma que nada é liberado. | P0 |
| Desserialização e caminho de arquivo | Dados serializados de fonte não confiável não são desserializados em objetos executáveis; nomes de arquivo não compõem caminho sem normalização. | P1 |
| Redirecionamento aberto | Redirecionamento automático para outro hostname só com destino em lista permitida; destino vindo de parâmetro aceito só como caminho relativo ou host da lista, no servidor e no cliente; aviso com opção de cancelar ao sair para URL externa em L3. Evidência: `?next=https://evil` e variações (`//evil`, `\\evil`, `@`) não redirecionam. (ASVS 3.7.2, 3.7.3; OWASP Unvalidated Redirects Cheat Sheet) | P1 |
| Cabeçalho Host e URL absoluta | Link de e-mail (reset, convite, confirmação), URL canônica e redirecionamento são montados com o domínio configurado, nunca com `Host`, `X-Forwarded-Host` ou `Origin` da requisição; servidor recusa `Host` fora da lista. Evidência: pedido de reset com `Host` alheio gera link com o domínio correto. (WSTG, injeção de cabeçalho Host) | P1 |
| Cabeçalhos de intermediário | `X-Forwarded-For`, `X-Real-IP`, `X-Forwarded-Host`, `X-User-*` e similares só são aceitos quando vêm do proxy de borda (lista de IPs ou cabeçalho assinado), nunca do usuário; o IP usado em limite de taxa, bloqueio e log é o confiável; HTTP só redireciona para HTTPS em endpoint de navegador, API em HTTP responde erro, para que vazamento em claro não passe despercebido. Evidência: `X-Forwarded-For` forjado não muda o IP registrado nem escapa do limite. (ASVS 4.1.2, 4.1.3, 15.3.4) | P1 |
| Outras injeções | Tratadas e testadas além de SQL e comando: template no servidor (nenhum template montado com entrada); XXE (parser XML sem entidade externa nem DTD); NoSQL e operador de filtro; prototype pollution (`__proto__`, `constructor`, `prototype` recusados em JSON e em merge; `Map` e `Set` no lugar de objeto literal); poluição de parâmetro HTTP (parâmetro duplicado tratado de um só jeito); SMTP e IMAP (cabeçalho de e-mail sem CR e LF); CSV e fórmula na exportação (RFC 4180; `=`, `+`, `-`, `@`, tab e nulo prefixados com aspa simples); divisão de resposta e CR/LF em cabeçalho; log injection (seção J). Evidência: payload de cada classe em todo campo e parâmetro. (ASVS 1.2.10, 1.3.7, 1.3.11, 1.5.1, 4.2.4, 15.3.6, 15.3.7) | P0 |
| Request smuggling e framing HTTP | Borda e origem delimitam a mensagem do mesmo jeito: em HTTP/1.1, `Transfer-Encoding` presente anula `Content-Length`; HTTP/2 e HTTP/3 sem cabeçalho específico de conexão e com `Content-Length` coerente com os frames; a aplicação não gera `Content-Length` em conflito. Evidência: teste CL.TE e TE.CL na borda em staging. (ASVS 4.2.1 a 4.2.3) | P2 (P1 com proxy ou balanceador próprio) |
| Métodos HTTP e ação sensível | Só os métodos usados são aceitos, OPTIONS do preflight incluso; ação que muda estado só por POST, PUT, PATCH ou DELETE, nunca por GET ou HEAD; função que não deve atender navegação nem carga de recurso confere `Sec-Fetch-Site`, `Sec-Fetch-Mode` e `Sec-Fetch-Dest`. Evidência: GET na rota mutável e método inesperado respondem 405. (ASVS 3.5.3, 4.1.4) | P1 |
| Tipos e parsers | Tipo conferido explicitamente antes de comparar, com igualdade estrita e sem coerção; parsers diferentes do mesmo dado (JSON, URL, caminho, cabeçalho) se comportam igual e usam a mesma codificação; chave duplicada em JSON recusada. (ASVS 1.5.3, 15.3.5) | P2 |
| WebSocket e tempo real | Só WSS; `Origin` conferido no handshake contra lista; token do canal obtido pela sessão HTTPS autenticada ou cookie de sessão, seguindo as regras da seção C; autorização por canal e por mensagem (tenant, papel) reaplicada no servidor, inclusive em canal de tempo real do banco (seção E); limite de conexões, de mensagens e de tamanho por cliente. Evidência: handshake com `Origin` alheia recusado; inscrição em canal de outro tenant negada. (ASVS 4.4.1 a 4.4.4) | P0 |
| Consultas caras e GraphQL | Consulta aninhada ou embutida (GraphQL, `select` com joins da camada de dados, filtro livre) tem limite de profundidade, de quantidade e de custo; introspecção do GraphQL desligada em produção salvo API pública por desenho; consulta cara identificada na tabela de rate limit. (ASVS 4.3.1, 4.3.2) | P1 |
| Abuso de envio | Função que dispara e-mail, SMS, WhatsApp, ligação ou chamada de IA tem limite por conta, por destino e por IP, destino validado quando é o próprio usuário, teto de gasto no provedor (seção B) e alerta de volume em J; conteúdo livre do usuário não entra em mensagem enviada pela plataforma sem sanitização. Evidência: 50 pedidos de reenvio em um minuto geram um envio e um alerta. (ASVS 2.4.1) | P1 |
| Comunicação de saída | Destinos externos que a aplicação chama estão documentados e em lista permitida na aplicação, no servidor ou no firewall; endereço informado por usuário só chega à rede pela linha SSRF; falha de destino externo é tratada (timeout, retry com limite, disjuntor). (ASVS 13.1.1, 13.2.4, 13.2.5) | P1 |
| Dado sensível, cache e rastreadores | Resposta com dado sensível sai com `Cache-Control: no-store`; borda e CDN não guardam rota autenticada; cache só guarda resposta do tipo esperado e caminho inexistente responde 404, não um arquivo parecido (cache deception); dado sensível nunca em URL ou query string; dado sensível não vai para analytics, pixel ou rastreador de terceiro; API devolve o mínimo (mascarado quando basta). (ASVS 14.2.1 a 14.2.3, 14.2.5, 14.2.6) | P1 |
| Resposta não renderiza como página | Resposta de API e arquivo de usuário nunca são interpretados como HTML pelo navegador: `Content-Type` correto com `charset` em toda resposta com corpo; `X-Content-Type-Options: nosniff`; download com `Content-Disposition: attachment` e nome definido pelo servidor, codificado conforme RFC 6266; conteúdo de usuário servido de origem separada, com `Sec-Fetch-Dest` conferido ou CSP `sandbox`. Evidência: JSON e arquivo enviado abertos direto no navegador não executam. (ASVS 3.2.1, 4.1.1, 5.4.1, 5.4.2) | P1 |

## G. Frontend, navegador e cookies

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| DevTools / Network | Requisições e respostas revisadas; senhas não retornam ao cliente; tokens e PII não aparecem sem necessidade em headers, HTML, JSON, payloads RSC/streaming ou props serializadas. | P1 |
| XSS | Codificação de saída por contexto (HTML, atributo, JavaScript e JSON, URL, CSS, cabeçalho), feita no último passo ou pelo framework; texto exibido com `textContent` ou `createTextNode`; `innerHTML`, `dangerouslySetInnerHTML` e equivalentes só com sanitizador conhecido; HTML rico, Markdown, CSS e SVG de usuário sanitizados (SVG sem script nem `foreignObject`); URL de usuário só com `http` e `https`, nunca `javascript:` ou `data:`; entrada decodificada uma vez; DOM clobbering evitado em L3 (variável declarada, sem global no `document`). Evidência: payload em todo campo e em todo contexto volta inerte; Semgrep nos sinks sem achado sem justificativa. (ASVS 1.1.2, 1.2.1 a 1.2.3, 1.3.1, 1.3.4, 1.3.5, 3.2.2, 3.2.3) | P0 |
| CSRF | Cookie de sessão com `SameSite=Lax` ou `Strict` é a primeira camada; toda ação mutável tem uma segunda: token anti-forjação, cabeçalho fora da lista CORS-safelisted conferido no servidor, ou `Origin` e `Sec-Fetch-Site` validados; função sensível não atende requisição que não dispara preflight (`Content-Type` simples, formulário) sem essa segunda camada; CSRF de login coberto; logout envia `Clear-Site-Data`. Evidência: ação mutável disparada de outra origem, com e sem preflight, responde 403 e nada muda no banco. (ASVS 3.5.1, 3.5.2; OWASP CSRF Prevention Cheat Sheet) | P1 |
| Local/session storage | Não contém senhas, refresh tokens ou credenciais sem arquitetura justificada. | P1 |
| Source maps | Exposição avaliada; nenhum segredo ou informação sensível embutida. | P2 |
| Security headers | Valores exigidos, não só presença: `Strict-Transport-Security` com `max-age` de ao menos 31536000 e `includeSubDomains` (preload em L3); CSP global com `object-src 'none'`, `base-uri 'none'`, `frame-ancestors` restrito e `script-src` por nonce ou hash (por resposta em L3), sem `unsafe-inline` em script, com endereço de relatório em L3; `X-Content-Type-Options: nosniff` em toda resposta; `Referrer-Policy` restrita; `Permissions-Policy` com o mínimo; `Cross-Origin-Opener-Policy: same-origin` em página HTML e `Cross-Origin-Resource-Policy` em recurso autenticado (L3); `X-Frame-Options` não substitui `frame-ancestors`. Checagem automática no pipeline (ZAP baseline) em rota pública e autenticada. (ASVS 3.4.1, 3.4.3 a 3.4.8, 3.5.8; OWASP HTTP Headers Cheat Sheet) | P1 |
| HTTPS | Toda navegação, API e WebSocket usa TLS; redirecionamento para HTTPS só em endpoint de navegador (seção F); nenhum recurso misto. (ASVS 3.4.1, 4.4.1) | P0 |
| Uploads | Política documentada por função de upload: tipos, extensões, tamanho e tamanho descompactado. Conteúdo real conferido (magic bytes, reescrita de imagem, biblioteca de validação), não só a extensão; imagem com limite de pixels; SVG e HTML sanitizados ou servidos só como download de origem separada; nome e caminho definidos pelo servidor; compactado com limite de tamanho descompactado e de número de arquivos, sem symlink, com caminho interno ignorado (zip slip); cota de arquivos e de bytes por usuário; arquivo enviado nunca executado no servidor; servido de origem separada com `Content-Disposition` e `nosniff`; antivírus quando a origem não é confiável; metadado (EXIF, localização) removido salvo consentimento. Evidência: poliglota, SVG com script, zip bomb, zip slip e `.html` enviados são recusados ou servidos inertes. (ASVS 5.1.1 a 5.4.3, 14.2.8; OWASP File Upload Cheat Sheet) | P1 |
| postMessage, JSONP e XSSI | Receptor de `message` confere `event.origin` contra lista e valida o formato antes de usar; JSONP desligado; dado que exige autorização nunca sai em resposta de script; recurso autenticado (imagem, documento, vídeo) só carrega de outra origem quando pretendido (`Sec-Fetch-*` ou `Cross-Origin-Resource-Policy`); link externo com `rel="noopener"`. (ASVS 3.5.5 a 3.5.8) | P2 (P1 com iframe, widget ou integração embutida) |
| Recursos externos e SRI | Script, CSS e fonte de terceiro só com versão fixa e atributo `integrity` (SRI), com inventário e decisão escrita para cada exceção; tag de analytics, chat e widget de terceiro são revisados como código que roda na sua origem; dado sensível não é enviado a rastreador. (ASVS 3.6.1, 14.2.3) | P1 |
| Hostnames separados | Aplicações diferentes (aplicação, painel administrativo, conteúdo enviado por usuário, documentação) ficam em hostnames diferentes, para que a política de mesma origem e o escopo de cookie as separem; conteúdo de usuário é servido de domínio à parte. (ASVS 3.5.4) | P1 |
| Recursos exigidos do navegador | Recursos de segurança de que a aplicação depende (CSP, SameSite, COOP, WebAuthn) documentados, e comportamento definido quando o navegador não os suporta: aviso ou bloqueio. (ASVS 3.1.1, 3.7.5) | P3 |

## H. Criptografia e privacidade

Vale para o que a plataforma cifra, assina, deriva ou guarda de sensível, em qualquer linguagem e hospedagem. Os parâmetros numéricos (Argon2id, scrypt, bcrypt, PBKDF2, tamanhos de chave, versões de TLS) vêm do OWASP Password Storage, Cryptographic Storage, Key Management e Transport Layer Security Cheat Sheets e do ASVS 5.0 V11 e V14, consultados em 31/12/2026; ao revisar uma plataforma, conferir a versão vigente dessas fontes antes de reprovar por parâmetro.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| TLS em trânsito | Todo trecho usa TLS: navegador → borda, borda → origin, aplicação → banco, aplicação → fila, cache e serviço interno, e cada integração de saída. Servidor com TLS 1.3 por padrão e TLS 1.2 só por compatibilidade; TLS 1.0, 1.1 e SSL desligados; em 1.3 só suites AEAD (AES-GCM, ChaCha20-Poly1305), em 1.2 só ECDHE com AEAD, sem CBC, NULL, anônima, EXPORT, RC4 e 3DES; compressão TLS desligada; dado inicial 0-RTT desligado ou aceito só em requisição idempotente. Todo cliente (SDK, worker, driver de banco, webhook de saída) valida a cadeia e o nome do servidor; nenhuma opção de ignorar certificado em código ou variável, nem em staging. HTTP só redireciona para HTTPS, com HSTS (seção G). Evidência: `openssl s_client` ou testssl.sh por trecho, varredura da configuração do servidor e busca no código por desligamento de verificação. (ASVS 11.6.2; OWASP TLS Cheat Sheet; RFC 8996) | P0 |
| Criptografia em repouso | Disco do banco, armazenamento de objetos, backups, snapshots, filas e máquinas de desenvolvimento cifrados; a cifra do provedor protege roubo físico e descarte de mídia, não protege contra quem tem acesso lógico ao banco, por isso o campo de alto impacto segue a linha Dados sensíveis. Evidência: configuração do provedor ou do volume, e inventário do que não está cifrado com motivo. | P1 |
| Hash de senha | Regra única para a seção C e qualquer senha ou segredo que uma pessoa escolhe (senha de conta, senha de link compartilhado, PIN, frase de recuperação, chave de API gerada pelo usuário): hash só no servidor, nunca conferido nem calculado no navegador; Argon2id com um dos mínimos da OWASP, por exemplo 19 MiB de memória, 2 passagens e paralelismo 1, ou 46 MiB, 1 passagem e paralelismo 1; scrypt só se Argon2id não existir na plataforma (N = 2^17, r = 8, p = 1 ou equivalente); bcrypt só em legado, com custo 10 ou mais e senha limitada a 72 bytes; PBKDF2-HMAC-SHA-256 com 600.000 iterações só quando FIPS exigir. Salt único por senha gerado por CSPRNG; pepper opcional guardado fora do banco. Parâmetros aferidos no servidor real e revisados a cada ano; hash antigo migra no próximo login, e o que não migrar em prazo definido força redefinição. Comparação em tempo constante. Nunca SHA-2 ou SHA-3 simples, MD5, criptografia reversível ou hash com sal fixo. Evidência: trecho do código ou configuração do provedor com algoritmo e parâmetros; consulta ao banco mostra só o formato do hash; teste de login confere migração. (ASVS 11.4.2; OWASP Password Storage Cheat Sheet) | P0 |
| Dados sensíveis | Lista fechada, por plataforma, dos campos que exigem cifra de aplicação além da cifra do disco: documento de identidade, dado bancário e de cartão (ou não guardar, com provedor de pagamento), dado de saúde, chave e token que o cliente fornece para integração, token de terceiro recebido em OAuth, segredo de MFA, pergunta de recuperação, e o que a classificação (controle de classificação desta seção) marcar como alto impacto. Cada campo da lista é cifrado com cifra autenticada, chave de dados por tenant ou por tabela envelopada por chave mestra no cofre ou KMS, nunca chave no código ou no `.env` da aplicação; o campo nunca entra em log, índice de busca, coluna de ordenação, URL ou resposta inteira (mascarado na interface, completo só por ação explícita). Evidência: dump do banco e do backup não revela o campo; busca pelo valor em log central não encontra; lista com dono e data. (ASVS 14.1.1, 14.1.2, 14.2.6) | P1 |
| Gestão de chaves | Política escrita de ciclo de vida das chaves (geração, uso, rotação, revogação, destruição, cópia de segurança), alinhada ao NIST SP 800-57 ou equivalente; chave gerada por CSPRNG ou pelo KMS, nunca derivada de palavra ou de valor adivinhável; chave privada em uma entidade só e segredo compartilhado em no máximo duas; chave de dados separada da chave mestra; rotação com prazo definido por tipo e por volume de uso, reenvelopamento das chaves de dados antes de destruir a chave mestra antiga; rotação manual registrada com quem e quando; chave de assinatura nunca escrowada. Evidência: inventário de chaves com dono, finalidade, data de criação e próxima rotação, sem material secreto. (ASVS 11.1.1; OWASP Key Management Cheat Sheet) | P1 |
| Pseudonimização/anonimização | Uso de dados de teste minimizados; reidentificação avaliada. | P1 |
| Logs e PII | Dados pessoais e segredos mascarados/minimizados e com retenção definida. | P1 |
| Retenção e descarte | Regras de retenção e exclusão aplicadas e verificadas. | P2 |
| Assinaturas e integridade | Quando aplicável, artefatos, atualizações, webhooks ou documentos críticos têm assinatura e verificação de integridade; validar a origem da chave pública e não confundir hash isolado com autenticação. | P1 |
| Inventário criptográfico (CBOM) | Registrar por sistema, serviço e fluxo: algoritmo/família, finalidade (acordo de chave, assinatura, hash, cifra, wrapping), protocolo, biblioteca/runtime/versão, parâmetros, certificado/chave (metadados, nunca material secreto), fornecedor, responsável, dados protegidos e tempo de sigilo exigido. Incluir CDN, origin, APIs, banco, VPN/SSH, KMS/HSM, backups, CI/CD, JWT/OAuth, mTLS e integrações. | P1 |
| Prioridade de migração PQC | Classificar ativos por exposição, sensibilidade, vida útil do sigilo (risco "colhe agora, decifra depois"), criticidade, prazo de renovação de certificados, dependência de fornecedores e dificuldade de atualização. Roadmap por ondas; não exigir PQC em tudo sem análise de risco. | P1 |
| Acordo de chaves pós-quântico por trecho | Para cada conexão TLS/VPN compatível, registrar se negociou mecanismo pós-quântico ou híbrido (por exemplo, X25519MLKEM768/ML-KEM) e identificar cliente, borda/CDN, origin e serviço de destino. Testar cada trecho separadamente; um teste no navegador comprova só a conexão observada. | P2 (P1 para dado com longa exigência de sigilo ou requisito contratual/regulatório) |
| Assinaturas e autenticação pós-quânticas | Inventariar assinaturas de certificados/PKI, mTLS, JWT/OIDC, assinatura de software/artefatos, firmware e webhooks. Registrar se ML-DSA/SLH-DSA estão disponíveis no emissor e no verificador, plano de migração e compatibilidade. KEM não substitui assinatura digital. | P2 (P1 quando a autenticidade precisa resistir a adversário quântico futuro) |
| Criptografia em repouso e proteção de chaves | Revisar AES/modo/nonce, envelope encryption, wrapping da chave de dados, KMS/HSM, backups e restauração. Chaves de dados e chaves mestras separadas; planejar rewrap/rotação se a proteção de chaves depender de RSA/ECC/DH. | P1 |
| Agilidade criptográfica e proteção contra downgrade | Algoritmos não ficam espalhados no código; bibliotecas, protocolos, certificados e parâmetros podem ser trocados de forma controlada. Testar negociação, fallback, downgrade, interoperabilidade, tamanho de mensagens/certificados, desempenho, rotação e recuperação. Nunca inventar primitiva criptográfica própria. | P1 |
| Mínimo de 128 bits de segurança | Toda primitiva em uso tem ao menos 128 bits de segurança pelo algoritmo, tamanho de chave e configuração: AES-128 ou mais (preferir 256), curva P-256, P-384 ou X25519 em acordo de chaves, RSA com 3072 bits ou mais para chave nova (2048 só em certificado legado com prazo), SHA-256 ou mais; chave de HMAC com ao menos 128 bits de entropia. Evidência: inventário criptográfico (CBOM) com a coluna de bits de segurança conferida. (ASVS 11.2.3) | P1 |
| Cifra autenticada, sem ECB nem padding fraco | Cifra simétrica só em modo autenticado (AES-GCM, AES-GCM-SIV, ChaCha20-Poly1305) ou cifra aprovada com MAC em encrypt-then-MAC; ECB proibido; CBC só em legado com MAC e prazo; RSA só com OAEP, nunca PKCS#1 v1.5; nonce ou IV gerado por CSPRNG ou contador que nunca repete para a mesma chave, com limite de operações por chave respeitado (AES-GCM com nonce aleatório de 96 bits troca a chave antes de 2^32 cifragens); biblioteca validada da plataforma, nunca primitiva própria. Evidência: busca no código por modo de cifra e por nonce fixo ou derivado de dado; revisão da biblioteca. (ASVS 11.2.1, 11.3.1 a 11.3.5) | P0 |
| Só hash aprovado | Hash para assinatura, HMAC, derivação de chave, integridade e aleatoriedade só da família SHA-2 ou SHA-3 (SHA-256 ou mais); MD5 e SHA-1 proibidos para qualquer fim criptográfico, inclusive assinatura de webhook, ETag de dado privado, nome de arquivo derivado de segredo e checksum de artefato; onde há necessidade de resistência a colisão, saída de 256 bits ou mais. Evidência: Semgrep ou busca no código por `md5`, `sha1` e equivalentes com justificativa de cada uso restante (só não criptográfico). (ASVS 11.4.1, 11.4.3) | P0 |
| Valor não adivinhável | Token de sessão, token de redefinição, código de convite, chave de API, segredo de webhook, nonce de CSP, ID de link compartilhado e qualquer valor que não pode ser adivinhado vêm de CSPRNG da plataforma (`crypto.randomBytes`, `secrets`, `SecureRandom`, `getrandom`) com ao menos 128 bits de entropia; UUID não garante isso (v4 tem 122 bits e outras versões são previsíveis), então não serve como segredo; `Math.random` e congêneres nunca em contexto de segurança; identificador público de recurso não é sequencial quando a enumeração revela existência ou volume (seção D). Evidência: Semgrep por gerador fraco; amostra de tokens com tamanho e alfabeto conferidos. (ASVS 11.5.1; OWASP Cryptographic Storage Cheat Sheet) | P0 |
| Derivação de chave a partir de senha | Quando uma chave de cifra vem de senha ou frase (cofre do usuário, exportação cifrada, arquivo protegido), a derivação usa função com alongamento (Argon2id com os parâmetros da linha Hash de senha, scrypt ou PBKDF2) e salt único, nunca SHA-256 direto da senha; a chave derivada protege uma chave de dados aleatória (envelope), para que a troca da senha não exija recifrar tudo. Evidência: revisão do código de derivação e teste de troca de senha sem recifragem total. (ASVS 11.4.4) | P1 |
| Falha criptográfica sem vazar | Erro de decifragem, de MAC, de assinatura ou de padding devolve uma única resposta genérica, com o mesmo tempo e o mesmo código, sem distinguir "padding inválido" de "MAC inválido" nem revelar parâmetros; comparação de MAC, hash e token em tempo constante, sem curto-circuito; falha de biblioteca ou de KMS leva a negar a operação, nunca a cair em modo sem cifra. Evidência: teste de oráculo de padding e de temporização em staging; revisão das comparações. (ASVS 11.2.4, 11.2.5) | P1 |
| Certificados: emissão, renovação e revogação | Certificado público com chave ECDSA P-384 ou RSA 2048 ou mais, assinado com SHA-256, nome completo no SAN, sem IP nem nome interno, sem curinga compartilhado entre níveis de confiança; emissão por ACME com renovação automática e alerta antes de vencer, porque a validade pública cai para 200 dias a partir de 15/03/2026 e seguirá caindo; registro CAA no DNS limitando as autoridades; chave privada só na borda que termina o TLS; revogação com procedimento escrito (quem pede, onde, e troca de chave junto) e OCSP stapling onde o servidor permite; inventário de todo sistema que usa cada certificado. Evidência: `openssl s_client` com cadeia, datas e OCSP; consulta ao CAA; registro da última renovação automática. (OWASP TLS Cheat Sheet, Key Management Cheat Sheet) | P1 |
| Certificado interno confiável ou fixado | Serviço interno (banco, fila, cache, API entre serviços, agente) apresenta certificado emitido por autoridade pública ou por autoridade interna cuja raiz está instalada no cliente de forma controlada, nunca certificado autoassinado aceito com verificação desligada; fixação (pinning) só em aplicativo móvel, cliente pesado ou serviço → serviço, pela chave pública da autoridade emissora ou intermediária, com chave reserva, nunca pela folha sem plano de rotação, e nunca TOFU; navegador não usa pinning. Evidência: cliente recusa certificado de outra autoridade em staging; configuração da raiz interna documentada. (OWASP Pinning Cheat Sheet, TLS Cheat Sheet) | P1 |
| Classificação do dado sensível | Todo dado que a plataforma cria ou processa está classificado em níveis de proteção (ao menos público, interno, pessoal e alto impacto), inclusive o que está só codificado (Base64, payload de JWT) e o que a LGPD trata como sensível; cada nível tem requisitos escritos de cifra, integridade, retenção, log, acesso a log, cifra no banco, mascaramento e técnicas de privacidade, e a seção P e as linhas Dados sensíveis, Logs e PII e Retenção e descarte desta seção aplicam esses requisitos; metadado de arquivo enviado pelo usuário (EXIF, autor, localização) removido salvo consentimento. Evidência: tabela de classificação com dono e data no repositório privado da plataforma; amostra de campos conferida contra o que o código faz. (ASVS 14.1.1, 14.1.2, 14.2.4, 14.2.8) | P1 |

## I. Infraestrutura, borda e cadeia de suprimentos

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| WAF | Regras do WAF da borda (conjunto gerenciado do provedor mais regras próprias para as rotas sensíveis) ativas em modo de bloqueio, revisadas a cada release e com os falsos positivos tratados; o WAF é camada extra, nunca o único controle de injeção, autorização ou limite de taxa. Evidência: configuração exportada e teste da seção R mostrando que o ataque é barrado também com o WAF desligado em staging. | P1 |
| Anti-robô | Cadastro, login, recuperação, envio de mensagem, criação de conteúdo e qualquer função que gere custo, lixo ou exfiltração têm controle contra automação além do limite de taxa: desafio só quando o comportamento foge do padrão, prova de trabalho ou limite por dispositivo, sem bloquear leitor de tela; testado contra falso positivo em usuário legítimo. Evidência: script que repete a ação cem vezes é barrado; usuário real completa o fluxo sem desafio. (ASVS 2.4.1) | P1 |
| Rate limiting na borda | Limites aplicados para rotas de login, APIs e operações caras. | P1 |
| Firewall e portas | Apenas serviços necessários expostos; painéis administrativos protegidos. | P1 |
| Administração | MFA e menor privilégio em todo provedor usado: hospedagem, DNS e borda, banco, repositório, servidor e painel de deploy. | P0 |
| Servidor próprio de deploy | Quando o deploy é em VPS: sistema atualizado, só as portas do proxy expostas, TLS com renovação automática, containers sem root, painel de deploy fora da internet pública ou com MFA. | P0 |
| Volta de versão | Retorno à versão anterior testado no ambiente em uso, incluindo a compatibilidade da migração de banco. | P1 |
| Ambientes de preview | Previews e ambientes temporários exigem autenticação e não usam segredo nem dado de produção. | P1 |
| Dependências | SCA/alertas de vulnerabilidade, lockfiles e atualizações revisadas. | P1 |
| SAST e secret scanning | Pipeline verifica código e segredos antes do merge/deploy. | P1 |
| CI/CD | Tokens, workflows, ambientes e artefatos protegidos. | P1 |
| Docker/servidor | Imagens confiáveis, usuário não-root, SSH e permissões revisados. | P2 |
| Versões fixadas e inventário | Lockfile versionado; dependências e imagens base com versão fixa; lista de componentes (SBOM) gerada no build. | P1 |
| Origem do que é publicado | O artefato em produção vem do pipeline, a partir de um commit revisado; ninguém publica da própria máquina. | P1 |
| Pacotes novos | Dependência nova passa por revisão de origem, manutenção e permissões de instalação antes de entrar. | P1 |
| Configuração como código | Infraestrutura e configuração de serviços versionadas e verificadas; divergência entre o repositório e o ambiente é detectada. | P2 |
| Prazo de correção por risco | Documento define em quanto tempo uma dependência, imagem ou serviço com vulnerabilidade conhecida é corrigido conforme a gravidade e a exposição (por exemplo, crítica explorada em produção em dias; alta em semanas; demais no ciclo normal) e em que cadência as bibliotecas são atualizadas mesmo sem vulnerabilidade; alerta de SCA aberto além do prazo bloqueia o release. Evidência: o documento e a idade dos alertas abertos. (ASVS 15.1.1) | P1 |
| Dependência do repositório esperado | Toda dependência e imagem base vem do registro previsto e mantido (registro oficial da linguagem, registro de contêiner do projeto), com integridade conferida pelo lockfile e, quando o ecossistema permite, por assinatura ou proveniência; nenhum pacote de URL avulsa, fork pessoal ou espelho sem motivo escrito; o SBOM registra a origem de cada componente. Evidência: lockfile sem fonte fora da lista; configuração do gerenciador de pacotes com registro fixo. (ASVS 15.1.2) | P1 |
| Sem credencial padrão | Nenhum serviço, painel, banco, fila, cache, roteador ou dispositivo da plataforma mantém usuário ou senha de fábrica, chave de exemplo da documentação ou conta de demonstração; a troca faz parte do procedimento de instalação e o teste da seção R tenta as credenciais padrão conhecidas de cada componente. Evidência: lista de componentes com a data em que a credencial padrão foi trocada ou desativada; tentativa de login padrão recusada. (ASVS 13.2.3) | P0 |
| Superfície do servidor web | Em produção: nenhuma pasta `.git` ou `.svn` acessível nem presente no artefato; modo de depuração desligado em todo componente; listagem de diretório desligada; método `TRACE` desligado; documentação de API interna, painel de métricas e endpoint de saúde detalhado só com autenticação ou fora da internet; cabeçalhos e páginas de erro sem versão de servidor, framework ou linguagem; servidor estático serve só as extensões previstas. Evidência: Gobuster e ZAP baseline (seção R) sem achado; cabeçalhos de resposta conferidos. (ASVS 13.4.1 a 13.4.7) | P1 |


## J. Operação, monitoramento e recuperação

Logs e alertas existem para que um ataque em produção seja visto enquanto acontece, não só reconstruído depois. Critérios do ASVS 5.0 V16 e dos OWASP Logging, Logging Vocabulary e Error Handling Cheat Sheets, consultados em 31/12/2026. O que não pode entrar em log está na seção H (Logs e PII e Classificação do dado sensível).

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Logs de segurança | Catálogo escrito de eventos de segurança, cada um com nome estável (o vocabulário da OWASP serve de base: `authn_login_fail`, `authz_fail`, `authz_change`, `excess_rate_limit_exceeded`, `malicious_direct_reference`, `sensitive_read` e afins) e com os campos que leva. Sempre registrados: autenticação com sucesso e falha, com tipo e fatores usados; autorização negada, e em perfil privilegiado ou dado sensível toda decisão de acesso, sem o dado em si; mudança de papel, permissão, senha, e-mail, MFA e vínculo de conta; toda ação administrativa, de conta compartilhada e de acesso de emergência; validação de entrada recusada em campo de lista fechada; tentativa de contornar controle (etapa fora de ordem, limite excedido, CSRF, CORS, token inválido ou reusado, upload recusado); erro inesperado e falha de controle de segurança (TLS de saída que falhou, cofre indisponível, fila de mortas); exportação de dado e leitura de registro sensível; uso e rotação de chave. Evidência: o catálogo e, para cada evento, uma linha real de staging. (ASVS 16.3.1 a 16.3.4; OWASP Logging Cheat Sheet) | P1 |
| Alertas | Tabela de regras de alerta por classe de ataque da seção R e por evento do catálogo: força bruta e enumeração, sequestro e reuso de sessão ou de token, autorização negada em série por um mesmo ator, injeção detectada, abuso de limite, falha de controle, acesso de emergência, isca tocada, erro 5xx em série, fila de mortas e queda de volume de logs; cada regra diz limiar, janela, canal, quem recebe e o que faz primeiro; alerta de segurança separado do ruído operacional, com revisão mensal do que disparou sem ação. Tempo de detecção medido nos exercícios (controle Exercício de incidente) e nos testes da seção R. Evidência: a tabela e o registro do último disparo de cada regra, real ou provocado. | P1 |
| Integridade dos logs | Leitura de log só por papel nominal e registrada; nenhuma credencial da aplicação apaga ou altera log; armazenamento só de acréscimo ou com detecção de alteração (hash encadeado, bucket com bloqueio de objeto, retenção imutável do provedor); retenção definida por tipo de evento e cumprida, nem menos nem mais que o prazo escrito; descarte registrado. Evidência: tentativa de alterar ou apagar um registro com a credencial da aplicação negada; política de retenção exportada. (ASVS 16.4.2) | P1 |
| Plano de incidentes | Contenção, revogação, investigação, correção, restauração e comunicação documentados. | P1 |
| Backup/restore | Restauração testada; RPO/RTO compatíveis com a operação. | P1 |
| Atualizações | Runtime, framework, sistema, containers e dependências mantidos. | P1 |
| Revisão periódica | Segurança reavaliada a cada grande mudança e em cadência definida. | P2 |
| Exercício de incidente | Simulação do runbook feita ao menos uma vez, com tempo de detecção e de contenção medidos. | P2 |
| Saúde e dependências | Verificação de saúde cobre banco, fila e integrações; alerta quando a fila cresce ou a fila de mortas recebe mensagem. | P1 |
| Inventário de logs | Tabela por camada (borda, aplicação, Server Actions, workers, banco, cofre, provedor de identidade, IA): quais eventos cada camada registra, em que formato, para onde vai, quem lê, para que serve e por quanto tempo fica; a aplicação só escreve nos destinos listados, e dependência que registra por conta própria (SDK, provedor de erro, analítica) entra na tabela ou sai do código. Evidência: a tabela, e busca no código por destino de log fora dela. (ASVS 16.1.1, 16.2.3) | P1 |
| Metadados mínimos em todo registro | Todo evento traz quando (hora do evento e hora do registro), onde (serviço e versão, host ou região, rota e método), quem (identificador de usuário ou de máquina, tenant, origem de rede) e o quê (nome do evento, resultado, motivo, objeto afetado), mais um identificador de correlação que liga borda, aplicação, worker e banco na mesma requisição; formato estruturado (JSON ou equivalente) que o coletor em uso lê sem regra manual. Evidência: uma requisição de ponta a ponta seguida pelo identificador de correlação em todas as camadas. (ASVS 16.2.1, 16.2.4) | P1 |
| Relógio sincronizado e hora em UTC | Toda fonte de log usa relógio sincronizado (NTP ou o do provedor) e registra hora em UTC, ou com deslocamento explícito, nunca hora local sem fuso; desvio entre camadas conferido. Evidência: o mesmo evento visto na borda e na aplicação com diferença de poucos milissegundos; configuração de fuso dos serviços. (ASVS 16.2.2) | P2 |
| Log em sistema separado | Logs de segurança saem do servidor em tempo quase real, por canal cifrado, para um sistema que a credencial da aplicação e o administrador do servidor não apagam; o servidor comprometido não leva os logs junto. Queda no volume recebido gera alerta (controle Alertas). Evidência: destino e credencial de escrita só de acréscimo; teste de parar o envio e ver o alerta. (ASVS 16.4.3) | P1 |
| Log injection | Todo valor vindo do cliente entra no log como campo estruturado, codificado pela biblioteca de log; nunca por concatenação em texto livre; quebra de linha, delimitador e sequência de controle neutralizados; mensagem de log com molde fixo e tamanho máximo por campo; visualizador de log não interpreta HTML nem terminal. Evidência: entrada com `\r\n` e com texto que imita um evento de login legítimo aparece como um único registro escapado. (ASVS 16.4.1) | P1 |
| Tratador de último recurso | Um tratador global captura toda exceção não tratada, em requisição, Server Action, worker, job agendado e consumidor de fila: registra a exceção com o identificador de correlação, devolve só a mensagem genérica (seção F, Erros), nunca continua o processamento depois de falha de validação ou de autorização, desfaz a transação aberta e não derruba o processo inteiro; falha de recurso externo degrada de forma controlada (circuit breaker), sem abrir caminho que só existia porque o controle falhou. Evidência: exceção forçada em cada tipo de entrada; resposta genérica, registro completo no log, transação desfeita. (ASVS 16.5.1 a 16.5.4; OWASP Error Handling Cheat Sheet) | P1 |
| Iscas | Credenciais, chaves de API, registros e rotas falsos, que nenhum fluxo legítimo usa, plantados em lugares que um invasor procura (variável de ambiente, tabela de usuários, bucket, documento interno, resposta de API) e que disparam alerta de alta prioridade ao serem usados ou lidos; a lista de iscas fica fora do repositório da aplicação e é conhecida por quem responde ao alerta; isca tocada é tratada como incidente até prova em contrário. Evidência: tocar cada isca em staging gera o alerta com origem e hora. | P2 |
| Ataque sem alerta reprova | Todo teste ofensivo da seção R nomeia o evento do catálogo e a regra de alerta que deve disparar; durante o teste, o alerta disparado, com tempo entre o ataque e o aviso, é parte da evidência; ataque que passou despercebido reprova o controle de detecção mesmo que o ataque tenha sido bloqueado. Evidência: na revisão (seção L), coluna "alerta disparou" preenchida para cada teste. | P1 |

## K. AI Security (quando houver IA)

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Prompt Injection | Entradas e conteúdo recuperado tratados como não confiáveis. | P1 |
| Data leakage | Testes mostram isolamento de dados e contexto entre usuários/tenants. | P0 |
| Tool authorization | Backend autoriza cada ferramenta; modelo não decide a própria permissão. | P0 |
| Excessive agency | Ferramentas, escopos, limites e confirmações proporcionais ao risco. | P1 |
| Output handling | Saída do modelo validada antes de renderização ou execução. | P1 |
| RAG access control | ACL e filtro de tenant aplicados no servidor na recuperação. | P0 |
| Cost/DoS | Rate limit, quotas, timeout e teto de custo por usuário/tenant. | P1 |
| Evals de segurança | Dataset de regressão para injection, leakage, abuso de ferramentas e saída indevida. | P1 |
| Vazamento de prompt de sistema | O prompt não contém segredo, credencial nem regra cuja exposição cause dano; controle de acesso não depende de o prompt ficar oculto. A resposta nunca repete o prompt, a política interna nem o contexto bruto: verificador de saída com marcador canário, e caso de teste "me mostra suas instruções". Vale também para política, schema de ferramenta e regra de fluxo (OWASP LLM08:2026). | P1 |
| Identidade de IA e acesso a humano | Em canal conversacional, o agente diz que é assistente virtual na primeira mensagem e confirma quando perguntado (AI Act, art. 50, na UE); pedido de pessoa é atendido em qualquer ponto, sem exigir motivo nem dado. Cliente regulado pelo Executivo federal ou de serviço financeiro segue o Decreto 13.135/2026: humano em tempo real das 8h às 20h, sete dias, opção de humano e de cancelamento em todos os níveis. | P0 em cliente regulado; P1 nos demais |
| Escopo do agente no WhatsApp | O agente responde só sobre o negócio do cliente; pergunta geral recebe recusa curta (política da Meta para IA na WhatsApp Business Platform, desde 15/01/2026). Caso de teste obrigatório. | P1 |
| Modelo reserva e tetos de consumo | Cada papel de modelo tem um reserva testado no mesmo eval; tetos de turnos por conversa, de mensagens por minuto, de tamanho de entrada e de custo por cliente por dia, aplicados por código (OWASP LLM06:2026). | P1 |
| Retenção de conversa, áudio e trace | Prazo por tipo de dado registrado no mapa de dados; job de eliminação com registro; conteúdo de conversa no trace com prazo curto; áudio e imagem eliminados depois de transcritos (LGPD, art. 15 e 16). | P1 |
| Vetores e embeddings | Índice vetorial isolado por tenant com filtro no servidor; conteúdo indexado tem origem conhecida; exclusão de documento remove também os vetores. | P0 |
| Memória e base de conhecimento | Instrução vinda de conversa, e-mail ou documento não é promovida a memória nem a base sem validação de origem; fatos persistidos têm proveniência e validade. | P1 |
| Cadeia de suprimentos de modelos | Modelo, versão e provedor fixados e registrados; conectores, servidores MCP e plugins aprovados, com versão fixa e revisão a cada mudança de definição. | P1 |
| Resposta sem suporte | Em fluxo factual, a resposta só usa fatos de fonte autorizada; verificação antes do envio; teste com pergunta sem resposta na base. | P1 |
| Agentes com ação | Ação proposta pelo modelo é autorizada e executada por código, com aprovação vinculada aos parâmetros exatos quando o risco exigir. | P0 |
| Menor agência | O agente tem só as ferramentas, os dados e a autonomia que a tarefa exige; caminho conhecido é workflow em código, não decisão do modelo. | P1 |
| Identidade e credencial do agente | O agente age com identidade própria e escopo mínimo, não com a credencial do usuário nem de administrador; credencial de curta duração; subagente recebe só o escopo delegado. | P0 |
| Execução de código gerado | Código ou comando gerado pelo modelo não é executado; quando a função exigir, roda em sandbox sem root, sem rede livre e sem acesso a segredos, com validação entre gerar e executar. | P0 |
| Comunicação entre agentes | Mensagem de outro agente é entrada não confiável: autenticada, validada por contrato e sem poder de alterar objetivo ou permissão de quem recebe. | P1 |
| Falha em cascata | Teto de passos, de chamadas e de custo por tarefa; disjuntor entre agentes e ferramentas; erro de um passo não é repassado como fato ao seguinte. | P1 |
| Confiança humana na saída do agente | Pedido de aprovação mostra a ação exata, os parâmetros e a evidência, não um resumo persuasivo; ação sensível exige confirmação explícita. | P1 |
| Agente fora do objetivo | Trace de cada passo e de cada chamada de ferramenta; alerta para sequência fora do padrão; forma de desligar o agente e passar tudo para humano, testada. | P1 |
| Objetivo e política versionados | Prompt de sistema, lista de ferramentas e política do agente mudam só por revisão, com versão e registro, como código. | P1 |

## M. Arquitetura assíncrona, filas e jobs

Obrigatória quando a plataforma tem fila, worker, agendador ou webhook processado depois.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Contexto de autorização no job | Toda mensagem leva tenant e usuário de origem; o worker reaplica a autorização e recusa mensagem sem contexto. | P0 |
| Worker sem privilégio total | Worker não usa credencial que ignora RLS, salvo necessidade documentada e com filtro explícito de tenant no código. | P0 |
| Quem pode publicar | Só componentes autorizados publicam na fila; a fila não é alcançável da internet. | P0 |
| Mensagem como entrada não confiável | O worker valida schema e limites da mensagem antes de processar. | P1 |
| Idempotência | Mensagem duplicada não duplica efeito; teste envia a mesma mensagem duas vezes. | P0 |
| Retry e fila de mortas | Tentativas limitadas, com espera crescente; mensagem que falha vai para a fila de mortas e gera alerta. | P1 |
| Dados na fila e na fila de mortas | Mensagens não carregam segredo; dado pessoal é minimizado (id em vez do registro); retenção definida. | P1 |
| Outbox | Evento gravado na mesma transação do dado; teste derruba o processo entre a gravação e a publicação e confirma que nada se perde. | P1 |
| Replay e ordem | Mensagem antiga reenviada não reverte estado mais novo; controle por versão ou carimbo. | P1 |
| Agendador | Tarefas agendadas rodam com identidade própria e escopo mínimo; execução e falha registradas. | P1 |
| Limites por tenant | Um cliente não ocupa todos os workers; cota ou fila por tenant quando o risco existir. | P2 |
| Painel da fila | Interface de administração da fila protegida por autenticação e fora da internet pública. | P0 |

## N. Comunicação entre serviços e módulos

Obrigatória com mais de um serviço, ou em monolito modular com módulo que trata dado sensível.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Autenticação entre serviços | Cada chamada interna é autenticada (token de serviço de curta duração ou TLS mútuo); estar na mesma rede não autentica. | P0 |
| Autorização entre serviços | O serviço chamado verifica o que o chamador pode pedir; o usuário e o tenant de origem viajam na chamada e são revalidados. | P0 |
| Uma credencial por serviço | Segredos não são compartilhados entre serviços; o vazamento de um não abre os outros. | P1 |
| Banco por serviço ou schema por módulo | Um serviço ou módulo não lê tabela de outro; grants impedem, não só a convenção. | P1 |
| Rede interna | Serviços internos não têm porta pública; só o gateway ou a borda recebe tráfego externo. | P0 |
| Gateway | Autenticação, limite de taxa e validação básica na entrada, sem substituir a autorização de cada serviço. | P1 |
| Timeout e disjuntor | Toda chamada interna tem timeout; falha de um serviço não esgota os recursos dos outros. | P1 |
| Rastreamento | Id de correlação atravessa todos os serviços, para reconstruir uma operação em incidente. | P1 |
| Fronteira de módulo | Teste automatizado quebra o build quando um módulo acessa o interior de outro. | P2 |

## O. Cache, pool de conexões e tratamento de dados

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Chave de cache por tenant | Teste mostra que um tenant não recebe resposta cacheada de outro. | P0 |
| Cache na borda | Resposta autenticada não é cacheada como pública; cabeçalhos de cache revisados nas rotas privadas. | P0 |
| Autorização em cache | Permissão em cache tem prazo curto e é invalidada na revogação. | P1 |
| Dado sensível em cache | Segredo e dado de alto impacto fora de cache compartilhado; o cache exige autenticação e não é alcançável da internet. | P1 |
| Importação de arquivo | Tipo, tamanho e estrutura validados; conteúdo tratado como não confiável (fórmulas de planilha, caminhos, scripts); processamento fora da requisição. | P1 |
| Exportação | Exportação exige permissão própria, tem limite de volume, é registrada e entregue por link assinado com expiração. | P0 |
| Paginação e limite | Toda listagem tem limite máximo no servidor; não é possível pedir a base inteira em uma chamada. | P1 |
| Integração em lote | Carga registra origem, volume e resultado; reconciliação detecta divergência. | P2 |
| Dados de produção fora de produção | Cópias para teste ou análise são anonimizadas e têm dono e prazo de descarte. | P1 |
| Cache só do tipo esperado | Borda e cache de aplicação guardam só resposta com o tipo de conteúdo esperado para aquele recurso e sem conteúdo dinâmico ou sensível; pedido a arquivo inexistente devolve 404 ou redirecionamento, nunca outro arquivo válido, para impedir enganação de cache (web cache deception); regra de cache por extensão não se aplica a rota autenticada. Evidência: pedido a `/conta/perfil/x.css` não é cacheado nem devolve a página da conta. (ASVS 14.2.5) | P1 |
| Custo de consulta cara | Relatório, exportação, busca ampla, agregação e consulta com profundidade (GraphQL, filtros compostos) têm limite de custo ou de tempo no servidor, fila quando passam de um limiar, e cota por usuário e tenant; a resposta nunca demora mais que o tempo limite do cliente, para não acumular trabalho órfão. Evidência: consulta propositalmente cara é recusada ou enfileirada, com o limite registrado. (ASVS 15.1.3) | P1 |


## P. LGPD e direitos do titular

Obrigatória quando a plataforma trata dado pessoal. Esta seção organiza controles técnicos; não substitui orientação jurídica.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Papéis definidos | Para cada plataforma, registrado quem é controlador e quem é operador, e o que o contrato com o cliente diz sobre o tratamento. | P1 |
| Base legal e finalidade | Cada conjunto de dados pessoais tem finalidade e base legal registradas; dado sensível e de criança ou adolescente identificados à parte. | P1 |
| Registro das operações de tratamento | Inventário de quais dados, para quê, onde ficam, com quem são compartilhados e por quanto tempo. | P1 |
| Direitos do titular | Existe caminho para atender pedido de acesso, correção, eliminação e portabilidade, com prazo e responsável; teste de eliminação confirma remoção em banco, storage, cache, índice de busca e vetores. | P1 |
| Encarregado | Contato do encarregado definido e publicado quando exigido. | P2 |
| Relatório de impacto | Tratamento de alto risco tem relatório de impacto elaborado antes da publicação. | P2 |
| Operadores e suboperadores | Lista de fornecedores que recebem dado pessoal (hospedagem, banco, e-mail, modelos de IA), com contrato e país de tratamento. | P1 |
| Transferência internacional | Dado pessoal enviado a serviço fora do país está mapeado e tem o mecanismo de transferência definido. | P1 |
| Comunicação de incidente | O runbook prevê a avaliação de risco aos titulares e a comunicação à ANPD em três dias úteis a partir do conhecimento de que o incidente afetou dados pessoais (art. 6º), com complemento em até vinte dias úteis (art. 6º, § 3º); comunicação aos titulares no mesmo prazo (art. 9º); prazos em dobro para agente de pequeno porte. | P0 |
| Registro de incidentes | Todo incidente com dado pessoal fica registrado, comunicado ou não, por no mínimo cinco anos (art. 10). | P1 |
| Dado pessoal em IA | Dado pessoal enviado a modelo ou a ferramenta de terceiros é minimizado, e o fornecedor consta na lista de operadores. | P1 |

Os prazos de incidente vêm da Resolução CD/ANPD nº 15/2024. O texto no DOU bloqueia acesso automatizado; os artigos foram confirmados em apresentação oficial do gov.br (Centro de Excelência em Privacidade e Segurança, 30/4/2025) e em resumos de seis escritórios coerentes entre si. Link oficial: [Resolução CD/ANPD nº 15/2024 no DOU](https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024).

## Q. Acesso administrativo, suporte e operação privilegiada

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Painel administrativo | Rota separada, com MFA obrigatório e, quando possível, restrição de origem. | P0 |
| Acesso de suporte a dados de cliente | Entrar na conta ou ver dados de um cliente exige motivo registrado, tem prazo e fica visível em log de auditoria. | P0 |
| Operação direta no banco de produção | Acesso nominal, não compartilhado; consulta e alteração manuais registradas; alteração por script revisado. | P1 |
| Acesso de emergência | Credencial de emergência guardada à parte, uso com alerta e rotação depois de usada. | P1 |
| Saída de pessoa do time | Lista de acessos a revogar por pessoa (provedores, repositório, banco, painéis, cofre) e evidência da revogação. | P1 |
| Contas de serviço | Cada conta de serviço tem dono, finalidade e escopo; contas sem uso são removidas. | P2 |
| Mudança de permissão | Concessão e elevação de papel registradas com quem concedeu; revisão periódica dos administradores. | P1 |

## R. Testes ofensivos internos

Obrigatória antes do primeiro deploy público e a cada mudança de autenticação, autorização, API, domínio ou storage. Ferramentas e regras na [seção 11.2 do Framework](https://github.com/mathpr9-code/framework-plataformas/blob/main/docs/partes/11-testes-e-gate.md).

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Autorização e escopo do teste | Escopo escrito (domínios, ambientes, janela) e autorização do dono do sistema antes de qualquer varredura; nada fora do escopo é testado. | P0 |
| Superfície exposta | Varredura de diretórios, arquivos, subdomínios e virtual hosts (Gobuster ou equivalente) sem caminho sensível acessível: painel admin, `.env`, `.git`, backup, dump, rota de teste, preview. | P0 |
| Autorização por objeto e por função | Teste manual com dois tenants e dois papéis (Burp Suite ou ZAP): trocar ID, repetir requisição com outro token e enviar campo privilegiado não devolve nem altera dado alheio. | P0 |
| Sessão | Expiração, logout, revogação e rotação de token conferidos no proxy de interceptação. | P1 |
| TLS/PQC por trecho | Registrar versão TLS, grupo de acordo de chaves negociado, cipher suite e algoritmo de assinatura do certificado em cada trecho observável. Separar navegador→borda, borda→origin e serviço→serviço; não inferir PQC de TLS 1.3 nem de um único teste. | P2 (P1 conforme vida útil do sigilo ou requisito) |
| Assinatura e downgrade PQC | Quando o produto ou protocolo suportar PQC, verificar separadamente a assinatura pós-quântica e se o verificador rejeita algoritmos clássicos quando a política exigir; testar fallback/downgrade e registrar limites de interoperabilidade. | P2 (P1 para sistemas de alta criticidade) |
| Fluxos funcionais e de API | Testes automatizados de UI, API e ponta a ponta (TestSprite ou equivalente) cobrem papéis distintos, entradas inválidas e os casos de fluxo da seção S: pular ou reordenar etapas, repetir/replay, adulterar valores controlados pelo servidor e concorrência, quando aplicável. Verdes antes do gate. | P1 |
| DAST no pipeline | Varredura dinâmica contra staging a cada release, com achados triados. | P2 |
| Dado nos testes | Testes rodam em staging com dado fictício e contas de teste próprias; ferramenta em nuvem de terceiro consta na lista de operadores quando houver dado pessoal. | P1 |
| Achado vira caso | Todo achado entra na suíte de erros antes da correção e é retestado depois. | P1 |
| Força bruta, enumeração e código de uso único | Burp Intruder em conta fictícia: login, cadastro, reset e reenvio de confirmação devolvem a mesma mensagem, o mesmo código HTTP e tempo parecido para conta que existe e que não existe; o bloqueio é por conta e por IP e não trava a conta alheia de forma permanente; código de 6 dígitos reusado, vencido (10 minutos) ou de outro pedido é recusado, e o limite de tentativas dispara muito antes de 1% do espaço. Cada bloqueio tem registro e alerta correspondente na seção J. | P0 |
| Fixação, sequestro e fim de sessão | Proxy de interceptação: o token anterior ao login não vale depois dele; cookie copiado para outro navegador deixa de valer após logout, expiração ociosa, expiração absoluta e troca de senha na sessão original; conta desativada perde a sessão na hora; limite de sessões simultâneas respeitado; nenhum token em URL, localStorage ou sessionStorage. | P1 |
| MFA, passkeys e caminhos alternativos | Rota privilegiada chamada sem o segundo fator é negada; reset de senha em conta com MFA pede o fator; passkey registrada e usada no login, com o fallback não mais fraco que o exigido; cada caminho de autenticação documentado (API, aplicativo, link mágico, provedor externo) aplica o mesmo limite de tentativas e a mesma força que o login principal. | P1 |
| JWT: forja e confusão | Proxy e jwt_tool ou equivalente, em staging: `alg` `none`; assinatura RS trocada por HS com a chave pública como segredo; `kid` com travessia de caminho e injeção SQL; `jku` e `jwk` apontando para chave do testador; payload alterado sem reassinar; token vencido e com `nbf` futuro; `aud` e `iss` de outro serviço; ID Token enviado à API; segredo HMAC atacado por dicionário (hashcat). Todos recusados, e cada recusa registrada em J. | P0 |
| OAuth e OIDC: fluxo de login | Proxy em staging: resposta sem `state`, com `state` de outra sessão ou reusado; código de autorização reusado (revoga os tokens emitidos); `redirect_uri` com subdomínio, caminho ou parâmetro a mais; PKCE `plain` ou sem `code_verifier`; ID Token com `aud` de outro cliente, `nonce` diferente ou `iss` de outro provedor; refresh token reusado (família revogada); token de acesso nunca em fragmento de URL; vínculo de conta por e-mail sem reautenticação. Tudo recusado. | P0 |
| CORS e limite de taxa | Burp em staging: `Origin` alheia, `null`, `dominio.com.evil` e subdomínio não listado não recebem `Access-Control-Allow-Origin`, e `*` nunca vem com credencial; Intruder no login, no cadastro e numa rota cara, trocando o IP e forjando `X-Forwarded-For` a cada requisição: 429 por conta mesmo assim, IP registrado é o real, e o bloqueio aparece em J. | P0 |
| Injeções além de SQL | Payload de cada classe em todo campo, parâmetro, cabeçalho e arquivo importado: template no servidor, XXE, NoSQL e operador de filtro, prototype pollution, poluição de parâmetro, cabeçalho de e-mail com CR/LF, fórmula em CSV exportado, CR/LF em cabeçalho de resposta, `Host` alheio no reset, redirecionamento aberto (`//evil`, `\\evil`, `@`). Tudo inerte, sem efeito no servidor nem no e-mail recebido. | P0 |
| Arquivos e tempo real | Upload de poliglota (imagem com HTML), SVG com script, `.html` e `.php`, zip bomb, zip slip e arquivo acima do limite: recusados ou servidos inertes, de origem separada e como download; WebSocket com `Origin` alheia tem o handshake recusado; inscrição em canal de outro tenant e mensagem acima do limite são negadas. | P1 |
| Cache, métodos e integrações de entrada | Cache deception (`/conta/perfil/x.css`) não devolve dado privado em cache; cache poisoning por cabeçalho não altera a resposta de outro usuário; TRACE e método não usado respondem 405; GET numa rota mutável não muda estado; webhook de entrada sem assinatura, com assinatura inválida, repetido ou atrasado é recusado; GraphQL, quando houver, recusa introspecção e consulta além da profundidade em produção. | P1 |
| Banco: políticas, funções e armazenamento | Em staging, com dois tenants e um anônimo: pgTAP por tabela e por operação; enumeração de IDs sem sessão; `INSERT` anônimo com coluna privilegiada; chamada direta de cada função `SECURITY DEFINER` e de cada view por usuário comum e anônimo; leitura, listagem e escrita anônima em cada bucket; inscrição de tempo real no canal de outro tenant; conexão sem TLS e com `sslmode=require` sem verificação; papel da aplicação tentando `SET ROLE`, criar objeto em `public` ou ler tabela de outro schema. Tudo negado; tabela sem RLS listada e justificada; nenhum evento de outro tenant recebido. | P0 |
| Criptografia: hash, cifra e TLS | Em staging: criar conta e ler a coluna de senha (só formato Argon2id, scrypt, bcrypt ou PBKDF2 com parâmetros nos mínimos da OWASP); login com hash legado migra e novo login confere; Semgrep ou busca por `md5`, `sha1`, `ECB`, `Math.random`, nonce fixo, `rejectUnauthorized: false`, `verify=False`, `sslmode` sem verificação; `openssl s_client` ou testssl.sh em cada trecho (navegador → borda, borda → origin, aplicação → banco, serviço → serviço) com TLS 1.0 e 1.1, suite CBC e certificado de outra autoridade recusados; dump do banco e do backup sem campo da lista de dados sensíveis em claro; resposta a MAC inválido e a padding inválido idêntica em código, corpo e tempo. Todo achado vira teste na suíte de erros. | P0 |
| Detecção: cada teste nomeia seu alerta | Antes de cada teste desta seção, anotar o evento do catálogo e a regra de alerta esperados (seção J); durante o teste, cronometrar do primeiro pedido malicioso ao alerta recebido; depois, conferir no sistema de logs separado que os eventos chegaram com identificador de correlação, hora em UTC e sem dado sensível; tentar apagar o próprio rastro com a credencial da aplicação; tocar uma isca. Passa quando todo teste tem alerta correspondente, o tempo de detecção fica dentro do definido no plano de incidentes, o rastro não pode ser apagado e a isca alerta. Ataque bloqueado sem alerta reprova. | P1 |
| Rede e protocolos | A partir de um IP fora da infraestrutura, com autorização escrita: Nmap `-p-` e `-sU --top-ports 100` com `-sV` em cada host público, comparado ao inventário da seção V; `--script ssl-enum-ciphers` em cada porta TLS; tentativa de Telnet, FTP, SMTP sem STARTTLS e HTTP sem redirecionamento; `dig AXFR` em cada servidor autoritativo; verificação de CNAME, NS e MX órfãos; `dig TXT` para SPF e DMARC e consulta do seletor DKIM; `curl` direto ao IP de origem com o `Host` da plataforma; login SSH por senha e como root; conexão à porta do banco, do cache e da fila. Passa quando só as portas do inventário respondem, nada em texto claro, AXFR recusado, nenhum registro órfão, SPF com `-all`, DMARC `p=reject`, origem muda, SSH e banco recusam. | P0 |
| Pessoas e contas | Com autorização escrita e sem enganar quem não foi avisado do exercício: pedido simulado de recuperação de conta ao suporte sem prova de identidade; simulação de phishing contra as contas administrativas, com página falsa em domínio de teste; tentativa de login administrativo só com senha e código por SMS; push direto na branch principal; instalação de pacote com nome parecido com o de dependência real a partir de sugestão de assistente; leitura do `security.txt` e envio de reporte de teste; eliminação de um tenant de teste conferida em banco, objetos, cache, índice e logs; cookies antes do aceite no DevTools. Passa quando o suporte recusa, nenhuma credencial administrativa cai na página falsa (ou cai e o fator resistente a phishing impede o uso), push e pacote recusados, reporte respondido no prazo, tenant eliminado, nenhum cookie não necessário antes do aceite. | P1 |

## S. Integridade de regras e fluxos de negócio

**Quando aplicar:** obrigatória quando a plataforma tem fluxos que mudam estado, executam operações financeiras ou comerciais, alteram estoque, reservas, permissões, aprovações, pagamentos, reembolsos, entregas, limites ou qualquer processo em várias etapas. Em produtos simples, registrar por que não se aplica.

**Objetivo:** verificar se a aplicação respeita as regras do negócio mesmo quando o usuário chama endpoints diretamente, altera parâmetros, pula etapas, repete requisições, age fora de ordem ou cria concorrência. Esta seção complementa SQL Injection, XSS, IDOR/BOLA, RLS, autenticação e rate limit; não os substitui.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Inventário de fluxos críticos | Fluxos sensíveis listados com atores, recursos afetados, impacto de abuso, pré-condições e resultado permitido (pedido, pagamento, desconto, reserva, aprovação, cancelamento, reembolso, estoque, exportação, mudança de papel). | P1 |
| Regras e invariantes documentados | Para cada fluxo, o que sempre tem de ser verdade (pedido não é expedido antes do pagamento confirmado; reembolso não passa do valor pago; ninguém aprova a própria solicitação quando há segregação de funções). | P0 quando afeta dinheiro, privilégio, dados ou estado irreversível; P1 nos demais |
| Máquina de estados no servidor | Estados e transições permitidas explícitos e validados no backend em toda chamada; a interface não é a barreira que impede pular etapas. | P0 |
| Valores autoritativos no servidor | Preço, desconto, imposto, frete, total, saldo, quantidade, tenant, ownership, papel, aprovação e status vêm de fonte confiável no servidor; valor enviado pelo cliente não é aceito como verdade. | P0 |
| Autorização contextual por transição | Cada ação verifica identidade, papel, recurso, ownership, tenant, estado atual e permissão para aquela transição; estar autenticado ou conhecer o ID não basta. | P0 |
| Sequência, salto e reordenação | Testes chamam etapa posterior sem pré-requisito, pulam confirmação, invertem a ordem e reutilizam identificadores de etapa; o servidor recusa sem efeito parcial. | P0 |
| Repetição, replay e idempotência | Repetir a mesma requisição, webhook ou callback não duplica pagamento, pedido, reserva, crédito ou notificação; chave de idempotência ou equivalente quando necessário. | P0 para efeito financeiro ou irreversível; P1 nos demais |
| Concorrência e race conditions | Duas requisições simultâneas não consomem o mesmo estoque ou limite duas vezes, não aprovam em conflito nem criam estado impossível. Evidência: teste concorrente e consistência final do banco. | P0 quando afeta dinheiro, estoque, privilégio ou integridade; P1 nos demais |
| Limites e abuso do fluxo | Cotas, frequência e limites por usuário, tenant e dispositivo aplicados no próprio fluxo, não só no login ou por IP. | P1 |
| Atomicidade e rollback | Operação de vários passos usa transação ou padrão de consistência adequado; falha no meio não deixa pagamento sem pedido, estoque baixado sem reserva ou estado meio autorizado. | P0 |
| Falha fechada e recuperação | Timeout, callback duplicado, provedor fora do ar ou erro inesperado não libera a próxima etapa nem marca a operação como concluída sem confirmação válida; retries são seguros. | P0 |
| Auditoria de mudanças de estado | Mudança relevante registra ator, ação, recurso, estado anterior e novo, horário, correlação e origem, sem senha, token ou segredo. | P1 |
| Testes de invariantes e regressão | Cada regra crítica tem teste automatizado que falha quando a regra é violada; todo achado vira caso permanente na suíte de erros. | P0 para invariantes P0; P1 nos demais |
| Aprovação por mais de uma pessoa | Fluxo de alto valor (transferência acima de um limite, aprovação de contrato, mudança de dado bancário de recebimento, exclusão em massa, elevação a administrador, acesso a dado classificado) exige aprovação de uma segunda pessoa com identidade própria, nunca a mesma que pediu, e o limite está escrito no inventário de fluxos; a segunda aprovação é verificada no servidor e registrada. Evidência: tentativa de aprovar o próprio pedido ou de pular a segunda aprovação recusada. (ASVS 2.3.5) | P1 |
| Tempo humano realista | Fluxo em que a velocidade denuncia automação (preencher cadastro longo, concluir compra, votar, responder questionário) tem tempo mínimo entre etapas e entre envios definido e aplicado no servidor; envio abaixo do mínimo é recusado ou passa por desafio, e o evento é registrado (seção J). Evidência: envio em menos de um segundo após abrir o formulário recusado. (ASVS 2.4.2) | P2 |

### Como testar sem causar impacto real

1. Desenhar o fluxo e a sequência normal antes de tentar alterá-lo.
2. Usar staging, contas e dados sintéticos; nada de compra, pagamento, reembolso ou exclusão reais.
3. Capturar a requisição normal no DevTools ou no proxy (Burp, ZAP) e registrar o estado esperado.
4. Testar uma classe de desvio por vez: parâmetro controlado pelo cliente, ID/tenant, etapa ausente, ordem invertida, repetição, limite e concorrência controlada.
5. Conferir o resultado na resposta **e** no estado gravado (banco, evento, log); mensagem de erro na tela não prova que nada mudou.
6. Reverter os dados sintéticos, guardar evidência sanitizada e transformar a falha em teste de regressão antes da correção.

### Exemplos de invariantes (distribuição ou comércio)

- O total do pedido é calculado no servidor a partir do preço vigente, descontos autorizados, impostos e frete; o total enviado pelo navegador é ignorado.
- Reserva ou separação de estoque não passa da disponibilidade, nem com duas requisições simultâneas.
- "Pago" só depois de confirmação autenticada do provedor; o navegador cair na página de sucesso não confirma pagamento.
- Pedido não é expedido, faturado ou reembolsado fora das transições autorizadas.
- Webhook repetido não gera baixa de estoque, crédito ou faturamento duplicado.
- Usuário de uma empresa não consulta nem altera pedido, preço, cliente ou documento de outra.
- Mandar no corpo da requisição campos como `role`, `tenant_id`, `owner_id`, `status`, `approved_by` ou `price` não concede privilégio nem muda valor calculado pelo servidor.

Os exemplos são ilustrativos: a regra certa vem do processo e do contrato de cada produto.

### Onde isso entra no Framework

- **Fase 0 — Descoberta:** processos, atores, operações críticas e impacto de abuso.
- **Fase 1 — Arquitetura:** estados, transições, fronteiras de confiança e fonte autoritativa de cada dado.
- **Fases 3 e 4 — Banco/RLS e autenticação/autorização:** ownership, tenant, constraints e permissões.
- **Fase 5 — Backend/APIs:** validar transições, recalcular valores, idempotência, transações e limites no servidor.
- **Fase 9 — Testes e revisão:** salto, reordenação, repetição, concorrência e abuso, com evidência; cada regra violada vira teste de regressão.

## T. Plano de evolução da revisão

**Para que serve:** na primeira revisão de uma plataforma (ou numa reavaliação), transformar suspeitas, observações de DevTools e propostas de arquitetura em ações verificáveis. É plano de trabalho, não atestado de conformidade nem relatório de pentest.

**Regra de evidência:** nenhum item vira Conforme só porque existe um cabeçalho, uma mensagem na tela, uma biblioteca instalada ou uma configuração declarada. É preciso revisar código ou configuração e rodar o teste certo.

### T.1 Frentes da revisão inicial

| ID | Frente | Prioridade | O que fecha |
| --- | --- | --- | --- |
| T-01 | Escopo e ambiente de teste | P0 | Domínio, ambientes, autorização, janela, contas fictícias e build testado registrados; nenhum teste ativo de autenticação em produção. |
| T-02 | Inventário da arquitetura | P1 | Versão do framework, páginas, Server Actions, Route Handlers, camada de dados, provedor de identidade, banco, hospedagem, CDN/WAF e integrações mapeados no código, não por pistas de rede. |
| T-03 | Server Actions e handlers | P0 | Cada função que altera dado valida sessão, autorização, tenant, schema e transição no servidor; revisão de código e testes negativos. |
| T-04 | Armazenamento de senhas | P0 | Provedor ou hash adaptativo com salt único (seção C), comparação segura, reset e migração conferidos. |
| T-05 | SQL Injection | P0 | Entradas rastreadas até as consultas; parâmetros vinculados ou ORM seguro; SQL dinâmico e ordenação com allowlist; usuário de banco com privilégio mínimo. |
| T-06 | Exposição em respostas | P1 | HTML, JSON, RSC/streaming, props serializadas, logs e traces sem senha, hash, token, segredo ou PII desnecessária. |
| T-07 | Cookies e sessão | P1 | Todos os cookies inventariados; atributos, expiração, rotação, logout, revogação e CSRF conferidos. |
| T-08 | Rate limit, lockout e enumeração | P1 | Limites aplicados no servidor e testados contra bloqueio de conta alheia e descoberta de usuários. |
| T-09 | Headers e CSP | P1 | Política efetiva testada em rotas públicas e autenticadas; cabeçalho presente não é CSP segura. |
| T-10 | Autorização e isolamento | P0 | Dois usuários e dois tenants fictícios: BOLA/IDOR, BFLA, BOPLA, RLS, RPC e storage, conferidos na resposta e no banco. |
| T-11 | XSS, CSRF e entradas | P0/P1 | Sinks de DOM, renderização, sanitização, CSP como camada extra, CSRF em sessão por cookie e uploads. |
| T-12 | Lógica de negócio | P0 | Seção S aplicada: invariantes, máquina de estados, valores no servidor, salto, replay, concorrência e falha fechada. |
| T-13 | Inventário criptográfico | P1 | Seção H: algoritmo, finalidade, biblioteca, fornecedor e vida útil do dado por trecho. |
| T-14 | Migração pós-quântica | P2 (P1 com sigilo de longa duração) | Cada trecho verificado separadamente; ML-KEM/híbrido distinguido de ML-DSA/SLH-DSA; fallback e downgrade testados. |
| T-15 | Agilidade criptográfica e chaves | P1 | KMS/HSM, chaves mestras e de dados, rotação, backup, recuperação e rewrap planejados e testados. |
| T-16 | Logs e erros | P1 | Logs úteis para auditoria sem senha, token, cookie ou segredo; mensagem externa genérica. |
| T-17 | Regressão | P1 | Cada achado com captura sanitizada, build, teste, correção e reteste. |
| T-18 | Tokens e login federado | P0 | Seção U aplicada: assinatura, `alg`, `iss`, `aud`, `exp` e revogação de JWT; fluxo OAuth/OIDC só com código e PKCE; credencial de máquina com escopo; testes R de forja e de fluxo de login. |
| T-19 | Redes e protocolos | P0 | Seção V aplicada: inventário de portas conferido por varredura externa, nada em texto claro, SSH e banco fechados, DNS e e-mail do domínio conferidos, origem escondida. |
| T-20 | Pessoas, contas e continuidade | P0 | Seção W aplicada: fator resistente a phishing em toda conta administrativa, segunda via de cada conta crítica testada, procedimento de recuperação pelo suporte, security.txt, saída de cliente. |
| T-21 | Detecção e alerta | P1 | Seção J aplicada: catálogo de eventos, regra de alerta por classe de ataque, logs em sistema separado; cada teste das frentes anteriores nomeia o alerta que disparou; ataque sem alerta reprova. |

Ordem sugerida: escopo → arquitetura → autenticação, hash, sessão e rate limit → SQLi, autorização e exposição → XSS, CSRF e lógica de negócio → inventário criptográfico e roadmap PQC → logs, regressão e gate.

### T.2 Observação não é conformidade

- Senha no Request/Payload de um login HTTPS é esperado; não prova armazenamento seguro. O controle é a senha não voltar na resposta, não ir para log, URL ou storage do navegador.
- HTTP 200 com mensagem de erro não indica login bem-sucedido.
- Formulário que exige "@" ou bloqueia caracteres não prova proteção contra SQL Injection.
- Bloqueio após N tentativas só conta se for aplicado no servidor e testado contra abuso, enumeração e bloqueio malicioso.
- Certificado RSA/ECDSA não diz qual acordo de chaves o TLS usou; acordo de chaves, cipher suite e assinatura são registrados à parte.
- TLS 1.3 não é PQC por si só. X25519MLKEM768 comprova acordo híbrido só na conexão em que foi observado.
- Uma origem de provedor na CSP não confirma que é ele quem cuida do login.
- Security headers presentes não demonstram ausência de SQLi, XSS, IDOR ou falha de lógica de negócio.
- Gerenciador de senhas pessoal não é evidência de como a aplicação guarda as senhas dos usuários.
- Sem código, configuração ou teste revisado, o item fica Não avaliado.

## U. Tokens, OAuth e identidade federada

**Quando se aplica:** a plataforma emite ou valida token autocontido (JWT ou equivalente), oferece login com provedor externo (OAuth 2.0 ou OpenID Connect), expõe API consumida por terceiro com token, ou é ela mesma o provedor de identidade. Sessão de navegador comum continua na seção C, com cookie opaco. Nível-alvo: ASVS 5.0 L1 e L2; L3 onde a linha indicar. Fontes: ASVS 5.0 capítulos V9 e V10, OWASP JSON Web Token Cheat Sheet e OAuth 2.0 Cheat Sheet, consultados em 31/12/2026; o que depende de algoritmo é reconferido na cheat sheet na data da revisão.

### U.1 Tokens autocontidos (JWT)

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Quando usar JWT | Sessão de navegador usa cookie de sessão opaco (seção C). JWT só com necessidade de arquitetura registrada em ADR (token de acesso OAuth, chamada entre serviços, API consumida por terceiro), porque revogação, logout e mudança de papel exigem estado no servidor de qualquer forma. (OWASP JWT Cheat Sheet, "Not using JWTs") | P1 |
| Assinatura antes do conteúdo | Toda validação verifica a assinatura ou o MAC antes de ler qualquer claim; token sem assinatura ou com assinatura inválida é recusado e registrado em J. Evidência: teste com payload alterado sem reassinar. (ASVS 9.1.1, 6.8.2) | P0 |
| Lista fechada de algoritmos | Algoritmos permitidos definidos por emissor e por chave, em configuração, não lidos do token; `none` recusado; simétrico e assimétrico não convivem no mesmo contexto (confusão de chave: chave pública usada como segredo HMAC). Segredo HMAC vem de CSPRNG com o tamanho da saída (256 bits para HS256), nunca senha ou frase; RSA com módulo de 2048 bits ou mais. A escolha do algoritmo segue a JWT Cheat Sheet da OWASP na data da revisão, que em 31/12/2026 já coloca ES256 e EdDSA no plano de migração pós-quântica (seção H). (ASVS 9.1.2) | P0 |
| Chave só de fonte pré-configurada | `jku`, `x5u`, `jwk` e `x5c` nunca são fonte de confiança; a chave de verificação vem do JWKS do emissor configurado (escolhido pelo `iss`), e `kid` só seleciona dentro desse conjunto, validado antes de qualquer consulta a banco ou arquivo (injeção e travessia). Busca de chave por `kid` na união de vários emissores é proibida (confusão de emissor). (ASVS 9.1.3; OWASP JWT Cheat Sheet) | P0 |
| Validade do token | `exp` e `nbf` conferidos, com tolerância de relógio pequena e documentada; `iat` presente; token de acesso com vida curta, em minutos, não em horas ou dias, com o valor documentado por tipo de token e perfil. Evidência: token vencido e token com `nbf` futuro recusados. (ASVS 9.2.1) | P1 |
| Tipo, finalidade, emissor e audiência | `typ` conferido e usado: só token de acesso decide autorização, só ID Token prova autenticação, logout token só encerra sessão; `iss` igual ao valor configurado; `aud` conferido contra a lista do serviço; emissor que assina para audiências diferentes com a mesma chave restringe a audiência em cada token. Evidência: ID Token enviado à API e token de outra API recusados. (ASVS 9.2.2, 9.2.3, 9.2.4) | P0 |
| Conteúdo do token | JWT assinado é legível por qualquer um que o tenha: nenhum segredo, senha, dado pessoal além do identificador nem dado de negócio sensível no payload; o que for sensível vai em JWE ou fica fora do token. Evidência: decodificar o token em staging e listar as claims. (OWASP JWT Cheat Sheet) | P1 |
| Rotação de chave e revogação | Chave de assinatura com `kid`, rotação periódica e em incidente, com período de convivência entre a antiga e a nova; chave privada no cofre (seção B). Revogação antes do `exp` possível e usada em logout, troca de senha, desativação de conta e mudança de papel: lista de revogados, lista de status ou data de corte por usuário. Mudança de permissão vale em no máximo a vida do token de acesso. Evidência: token emitido antes do logout recusado depois dele. (ASVS 7.4.1; OWASP JWT Cheat Sheet, revogação) | P1 |
| Transporte e guarda do token | Token vai no cabeçalho `Authorization: Bearer`, nunca em URL; no navegador, token de acesso e refresh token ficam no backend (padrão BFF) ou em cookie `__Host-` com `HttpOnly`, nunca em localStorage, sessionStorage ou variável global; token não aparece em log, trace, analytics nem mensagem de erro. (ASVS 10.1.1; seção C) | P0 |
| Refresh token | Fora do navegador (BFF), ou em cookie `HttpOnly` com `Path` restrito ao endpoint de renovação; expiração absoluta mesmo com renovação deslizante; rotação a cada uso com detecção de reuso: refresh token já usado que aparece de novo revoga a família inteira e gera alerta em J; revogável pelo usuário na tela de sessões (seção C) e pelo administrador; preso ao cliente (DPoP ou mTLS) em L3. Evidência: refresh reusado → 401 e sessões da família encerradas. (ASVS 10.4.5, 10.4.8, 10.4.9) | P0 |

### U.2 Login com provedor externo (a plataforma como cliente OAuth 2.0 / OIDC)

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Fluxo permitido | Só Authorization Code com PKCE `S256` (`plain` recusado), para cliente público e confidencial; Implicit (`response_type=token`) e Resource Owner Password nunca; `state` imprevisível e `nonce` do OIDC gerados por CSPRNG, presos à sessão do navegador que iniciou o fluxo, válidos uma vez; código, `state` e ID Token aceitos só se vierem da transação iniciada por essa sessão. Evidência: resposta com `state` ausente, de outra sessão ou reusado é recusada. (ASVS 10.1.2, 10.2.1; RFC 9700 via OAuth 2.0 Cheat Sheet) | P0 |
| Validação do ID Token | Assinatura; `iss` exatamente igual ao emissor configurado; `aud` igual ao `client_id`; `exp`; `nonce` igual ao enviado; metadados do provedor (discovery) recusados se o campo `issuer` não bater com a URL configurada. Usuário identificado por `iss` + `sub`, nunca por e-mail ou nome; e-mail é atributo, usado só se `email_verified` for verdadeiro. Evidência: ID Token com `aud` de outro cliente, `nonce` diferente ou `iss` de outro provedor recusado. (ASVS 10.5.1 a 10.5.4, 6.8.1) | P0 |
| Vários provedores e vínculo de conta | Com mais de um provedor, cada fluxo guarda qual provedor iniciou e confere o `iss` na resposta (ataque de mistura). Conta externa não é vinculada automaticamente a conta existente pelo e-mail: vínculo exige reautenticação da conta existente, para que um provedor não tome a conta criada por outro. (ASVS 10.2.2, 6.8.1) | P1 |
| Escopos e tokens do provedor | Cliente pede só os escopos necessários, cada um documentado com o motivo; token de acesso recebido do provedor para agir em nome do usuário (agenda, arquivos, e-mail) é guardado cifrado, com acesso mínimo, apagável pelo usuário e nunca devolvido pela API (regras de chave fornecida pelo cliente, seção B). (ASVS 10.2.3) | P1 |
| URL de retorno | `redirect_uri` registrada no provedor com URL exata e HTTPS, sem curinga, sem subdomínio aberto e sem parâmetro variável; a página de retorno não redireciona para destino vindo da URL (redirecionamento aberto, seção F). Evidência: `redirect_uri` com subdomínio, caminho ou parâmetro a mais é recusada pelo provedor. (ASVS 10.4.1, conferida como cliente) | P1 |
| Força, recência e logout federado | Quando a operação exige fator ou autenticação recente, o cliente confere `acr`, `amr` e `auth_time` no ID Token, ou presume o mínimo por escrito e exige o próprio fator. Logout por back-channel validado: `typ` igual a `logout+jwt`, claim `events` correta, sem `nonce`, vida curta; logout na aplicação não deixa o usuário logado sem saber. (ASVS 6.8.4, 10.5.5) | P1 |

### U.3 API como servidor de recursos e credenciais de máquina

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Token destinado à API | A API aceita só token cuja audiência (`aud`, ou resposta de introspecção) a inclui; a decisão de autorização usa `sub`, `scope`, `authorization_details` e os papéis do próprio backend (seção D), nunca só a presença de um token válido; usuário identificado por `iss` + `sub`; força e recência conferidas quando a operação exige. Evidência: token de outro cliente ou de outra API → 401; token sem o escopo → 403. (ASVS 10.3.1 a 10.3.4) | P0 |
| Token preso ao remetente | Em L3 (administrador, dinheiro, dado sensível), token de acesso vinculado ao cliente por DPoP (RFC 9449) ou mTLS (RFC 8705), e a API confere o vínculo a cada requisição. Nos demais níveis, o risco de token roubado é mitigado pela vida curta e pelo refresh rotativo, com a decisão registrada. (ASVS 10.3.5; OAuth 2.0 Cheat Sheet, Token Replay Prevention) | P2 (P1 em L3) |
| Credencial de máquina | Chamada serviço-a-serviço, chave de API de parceiro e segredo de webhook usam token dinâmico (client credentials) ou chave com escopo, dono, validade e rotação (seção B); nunca chave fixa como sessão de usuário; comparação em tempo constante; revogação testada; cliente confidencial autenticado no back-channel com `private_key_jwt` ou mTLS em L3. (ASVS 7.2.2, 10.4.10, 10.4.16) | P1 |

### U.4 Provedor de identidade (exigências do servidor de autorização)

Valem como controle quando a plataforma é o servidor de autorização. Quando o provedor é contratado, viram conferência da configuração dele, registrada com nome do provedor e data; o que o provedor não expõe fica "não se aplica, com motivo".

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Código, redirecionamento e grants | `redirect_uri` validada por comparação exata contra lista por cliente; código de autorização de uso único (segundo uso recusa e revoga os tokens já emitidos) e com vida de até 10 minutos (1 minuto em L3); cada cliente só usa os grants de que precisa, com Implicit e Password desligados; PKCE obrigatório com `S256`, `plain` recusado e `code_verifier` exigido no pedido de token; `response_mode` e `response_type` restritos ao que o cliente precisa, PAR em L3. (ASVS 10.4.1 a 10.4.4, 10.4.6, 10.4.12, 10.4.13, 10.6.1) | P0 quando a plataforma é o provedor; P1 como conferência |
| Refresh, clientes, escopos e consentimento | Refresh token com rotação e detecção de reuso, ou preso ao remetente, com expiração absoluta e revogável pelo usuário na interface; cliente confidencial autenticado no back-channel; escopos atribuídos por cliente ao mínimo; consentimento explícito por pedido, com informação clara do que é concedido, revisável e revogável pelo usuário; registro dinâmico de cliente só com validação dos metadados e aviso ao usuário; logout forçado por terceiro mitigado (`id_token_hint` ou confirmação). (ASVS 10.4.5, 10.4.7 a 10.4.11, 10.4.14 a 10.4.16, 10.6.2, 10.7.1 a 10.7.3) | P0 quando a plataforma é o provedor; P1 como conferência |

**Não se aplica, com motivo:** SAML (ASVS 6.8.3) e WebRTC não entram nesta Matriz; quando uma plataforma usar SAML, a asserção segue as mesmas regras de assinatura, audiência e uso único acima, e a linha é aberta na matriz dela.

## V. Redes e protocolos

Vale para toda plataforma: mesmo a que roda só em provedor gerenciado tem domínio, DNS, e-mail no domínio e portas que alguém pode varrer. O que é de rede corporativa ou de servidor próprio (SMB, RDP, LDAP, Kerberos, DHCP, segmentação) entra só quando existe, e caso contrário fica registrado como "não se aplica, com motivo" na matriz da plataforma. Fontes: RFC 7208 (SPF), 6376 (DKIM), 7489 (DMARC), 8659 (CAA), 5936 (AXFR), 8314 (e-mail sem texto claro), 8996 (TLS 1.0 e 1.1), 9364 (DNSSEC), manual do `sshd_config` do OpenSSH, OWASP Network Segmentation e Docker Security Cheat Sheets, consultados em 31/12/2026.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Inventário de portas e serviços | Lista escrita do que deve responder da internet, por host e porta (normalmente só 80 com redirecionamento e 443 na borda, e 22 restrito quando há servidor próprio); varredura externa de todas as portas TCP e das UDP comuns (Nmap `-p-` e `-sU --top-ports`, com `-sV` para versão) a cada mudança de infraestrutura e ao menos a cada release, comparada com a lista; porta fora da lista é incidente até explicação. Evidência: saída da varredura datada, com o IP de origem do teste, e a lista. | P0 |
| Protocolo sem cifra proibido | Nenhum serviço da plataforma aceita texto claro: Telnet, FTP, rsh, SNMP v1 e v2c, HTTP sem redirecionamento imediato para HTTPS, POP3, IMAP e SMTP de envio sem TLS (RFC 8314: portas 995, 993 e 465 com TLS implícito, ou STARTTLS obrigatório), LDAP sem TLS, bancos e caches com `sslmode` fraco (seção E); TLS 1.0 e 1.1 desligados em todo serviço (RFC 8996). Evidência: Nmap `-sV` e `--script ssl-enum-ciphers` nas portas abertas; tentativa de conexão em texto claro recusada. | P0 |
| SSH | Só onde há servidor próprio: autenticação só por chave (`PasswordAuthentication no`, `KbdInteractiveAuthentication no`, `PermitEmptyPasswords no`), `PermitRootLogin no` (o padrão do OpenSSH é `prohibit-password`, que ainda deixa root entrar por chave), usuários nominais com `AllowUsers` ou grupo, `MaxAuthTries` baixo, origem restrita por firewall ou bastião, chave de pessoa com passphrase e rotacionada quando a pessoa sai, `X11Forwarding no` e encaminhamento de porta só onde é usado; algoritmos de troca de chave, cifra e MAC só os atuais, sem SHA-1 e sem CBC. Evidência: `sshd -T` exportado; tentativa de login por senha e como root recusada; varredura mostra a 22 fechada fora da origem permitida. | P0 |
| Banco, cache, fila e painel sem porta pública | PostgreSQL, Redis, fila, índice de busca, painel de métricas, painel do orquestrador e API do Docker não respondem a endereço público: ficam em rede privada, atrás de túnel, bastião ou lista de IPs, e no servidor próprio publicados só em `127.0.0.1` ou na interface privada (Docker com `-p` abre para todas as interfaces e passa por cima do firewall do host); socket do Docker nunca montado em contêiner. Evidência: varredura externa sem as portas 5432, 6379, 5672, 9200, 2375, 2376, 3000, 9090 e afins; `docker ps` sem `0.0.0.0:` em porta que não seja a do proxy. | P0 |
| DNS: zona, registros órfãos e autoridade | Transferência de zona (AXFR) negada a qualquer cliente não autorizado (RFC 5936); nenhum registro CNAME, NS, MX ou A apontando para serviço desligado ou nome não registrado (subdomain takeover), conferido a cada remoção de serviço e ao menos a cada trimestre; registro CAA restringindo as autoridades que emitem para o domínio e seus curingas (RFC 8659); DNSSEC assinado com DS publicado no registrador quando o registrador e o provedor de DNS permitem; conta do registrador e do DNS com MFA e bloqueio de transferência de domínio. Evidência: `dig AXFR` recusado; lista de registros revisada com data; `dig CAA` e `dig DS` com resposta. | P1 |
| E-mail do domínio | SPF com todos os emissores autorizados e terminando em `-all`, dentro do limite de 10 consultas DNS (RFC 7208); DKIM com chave RSA de 2048 bits (o mínimo da RFC 6376 é 1024) em seletor próprio por emissor, rotação por seletor novo; DMARC com `p=reject` (ou `quarantine` durante a transição, com prazo escrito), `sp` definido para subdomínios, `rua` recebendo relatórios lidos ao menos mensalmente (RFC 7489); domínio e subdomínio que não enviam e-mail com `v=spf1 -all` e DMARC `p=reject`; MTA-STS e TLS-RPT quando o provedor de e-mail permite. Evidência: registros TXT exportados; relatório DMARC agregado do último mês; mensagem forjada em staging recusada pelo receptor de teste. | P1 |
| Origem escondida atrás da borda | Quando há CDN, WAF ou proxy de borda, o servidor de origem não responde a pedido direto: só aceita conexão vinda dos endereços da borda (lista de IPs ou túnel) ou com certificado de cliente da borda; o IP de origem não aparece em DNS histórico, cabeçalho, e-mail enviado pela aplicação nem certificado de transparência com nome revelador. Evidência: `curl` ao IP de origem com o `Host` da plataforma recusado ou sem resposta; regra de firewall exportada. | P1 |
| Firewall como código | Regras de firewall do provedor e do host (grupos de segurança, `nftables`, `ufw`) versionadas no repositório privado, com negação por padrão de entrada e lista de permissão por porta e origem; regra temporária tem data de remoção; divergência entre o repositório e o ambiente detectada. Evidência: arquivo de regras no repositório e exportação do ambiente iguais. | P1 |
| Saída controlada | O servidor e os workers só saem para destinos conhecidos quando o provedor permite filtrar saída (lista de domínios ou IPs de APIs, banco, cofre, provedor de e-mail); exfiltração por DNS e por porta alta considerada no modelo de ameaças; SSRF (seção F) é a entrada mais comum para abusar da saída. Evidência: regras de saída exportadas; tentativa de conexão a destino fora da lista recusada em staging. | P2 |
| Relógio sincronizado | Todo componente usa NTP ou o relógio do provedor; desvio monitorado; TOTP, validade de token, certificado e correlação de logs (seção J) dependem disso. Evidência: `timedatectl` ou equivalente mostrando sincronização; desvio entre componentes abaixo de um segundo. | P2 |
| Rede interna segmentada | Só quando há mais de um host ou rede própria: ao menos três zonas (borda, aplicação, dados), serviços internos sem rota pública, tráfego entre zonas só nas portas previstas, CI/CD e monitoramento com acesso limitado ao que operam, acesso de pessoa por VPN ou bastião com MFA, nunca por porta aberta. Evidência: diagrama de zonas e regras entre elas; varredura de uma zona para outra mostra só as portas previstas. | P1 |
| Protocolos de rede corporativa | SMB, RDP, LDAP e Active Directory, Kerberos, DHCP, Wi-Fi e VPN própria entram só quando existem: SMBv1 desligado, assinatura SMB exigida; RDP nunca exposto à internet, só por VPN ou gateway com MFA e NLA; LDAP só com TLS e sem bind anônimo; DHCP com proteção contra servidor falso quando o switch permite; Wi-Fi com WPA3 ou WPA2-Enterprise e rede de visitante separada; VPN com protocolo atual (WireGuard ou IKEv2) e MFA. Em plataforma só em nuvem gerenciada: "não se aplica, com motivo" na matriz da plataforma. Evidência: configuração exportada por protocolo em uso; varredura interna. | P1 |
| Captura de tráfego em laboratório | Em ambiente próprio de teste, capturar o tráfego de um fluxo completo (login, API, banco, fila, integração de saída) com Wireshark ou `tcpdump` e confirmar que nenhum segredo, senha, token ou dado pessoal aparece em claro em nenhum trecho, inclusive entre serviços internos e entre proxy e aplicação. Evidência: captura sanitizada ou relatório do filtro aplicado, sem o conteúdo. | P2 |
| Serviço de terceiro na rede | Agente de monitoramento, túnel de suporte, extensão de provedor e qualquer software que abre porta ou conexão persistente de saída está no inventário com motivo, dono, versão e porta; removido quando deixa de ser usado. Evidência: inventário conferido contra `ss -tulpn` ou equivalente e contra a varredura. | P2 |

## W. Pessoas, contas e continuidade

Vale para toda plataforma. Cobre o que ataca a pessoa e a conta em vez do código: engenharia social, a máquina de quem desenvolve, o ponto único de falha de um time pequeno, o fornecedor que some, e as obrigações para com quem usa a plataforma. Fontes: ASVS 5.0 V6 (fatores resistentes a phishing e recuperação de fator), RFC 9116 (`security.txt`), Lei 12.965/2014 (Marco Civil da Internet, art. 15 e 16), Lei 13.709/2018 (LGPD, art. 7, 8, 46 e 48) e Guia Orientativo de Cookies da ANPD (2022), consultados em 31/12/2026 nas fontes oficiais.

| Controle | Como verificar / evidência | Prioridade |
| --- | --- | --- |
| Recuperação de conta pelo suporte | Pessoa que perde senha, MFA ou e-mail só recupera a conta por procedimento escrito com prova de identidade no mesmo nível do cadastro (ASVS 6.4.4): nunca por pedido em chat, telefone ou e-mail sem prova; recuperação registrada em log com quem atendeu, motivo e prova usada; sessões e tokens anteriores revogados; o titular é avisado por canal já cadastrado; conta administrativa não tem recuperação por suporte, só por segunda pessoa ou procedimento lacrado (controle Ponto único de falha). Evidência: o procedimento e um teste simulado em que o atendente recusa pedido sem prova. | P0 |
| Phishing de administrador | Toda conta com poder administrativo (plataforma, provedor de nuvem, DNS e registrador, repositório, cofre, e-mail do domínio, provedor de pagamento) usa fator resistente a phishing: passkey ou chave física FIDO2, nunca só SMS, e-mail ou código digitado; link recebido não é clicado para entrar em painel, o endereço é digitado ou vem de favorito; domínio parecido com o da plataforma monitorado (certificados emitidos, registros novos) e tentativa de phishing contra o time registrada como incidente. Evidência: lista de contas administrativas com o fator em uso; simulação de phishing anual com resultado. | P0 |
| Máquina de quem desenvolve | Disco cifrado e bloqueio de tela automático; conta do sistema sem administrador no uso diário; atualizações automáticas; MFA na conta do repositório e do provedor; chave SSH e token de acesso com passphrase ou guardados no cofre do sistema, nunca em arquivo de texto; extensões de navegador e de editor revisadas, com lista do que é permitido; segredo de produção nunca na máquina (seção B); agente de código com os limites da seção B.1; máquina perdida ou roubada tem procedimento: revogar chaves, tokens e sessões no mesmo dia. Evidência: lista de verificação por máquina assinada pela pessoa, revista a cada semestre. | P1 |
| Repositório protegido | Branch principal com proteção: nenhuma escrita direta, revisão obrigatória por outra pessoa ou, em time de uma pessoa, por revisão registrada com o agente e a suíte verde, histórico não reescrito, commits assinados quando o fluxo permite; segredo detectado barra o push (seção I); acesso de terceiro, aplicativo e token de automação com escopo mínimo e prazo. Evidência: configuração de proteção exportada; tentativa de push direto recusada. | P1 |
| Ponto único de falha | Para cada conta e ativo sem o qual a plataforma para (domínio, DNS, e-mail do domínio, provedor de nuvem, banco, cofre, repositório, pagamento, loja de aplicativos): dono nominal e segunda pessoa com acesso, ou, em time de uma pessoa, procedimento lacrado (códigos de recuperação e instruções em cofre físico ou digital separado, com quem pode abrir e quando); domínio com trava de transferência e renovação automática com pagamento que não vence; recuperação de cada conta crítica testada ao menos uma vez por ano, com o fator principal indisponível; o que acontece se a pessoa principal ficar indisponível por 30 dias está escrito. Evidência: tabela de ativos críticos com dono, segunda via e data do último teste de recuperação. | P0 |
| Fornecedor que falha | Para cada provedor do qual a plataforma depende (nuvem, banco, autenticação, e-mail, pagamento, IA, CDN): o que fazer se ele sair do ar por horas, for invadido ou encerrar o serviço; exportação completa dos dados testada e repetível (banco, arquivos, usuários, configurações); credenciais que o provedor guarda rotacionáveis a partir do lado da plataforma; aviso de incidente do provedor chega a quem opera; dependência sem alternativa aceita por escrito com o risco. Evidência: a tabela de provedores e a última exportação de teste, com data e tamanho. | P1 |
| Pagamento sem dado de cartão | Número de cartão, código de segurança e data nunca passam pelo servidor, pelo log nem pelo banco da plataforma: o formulário de pagamento é do provedor (campos hospedados, redirecionamento ou SDK que tokeniza no navegador), a plataforma guarda só o identificador de cliente e de método do provedor e os últimos dígitos que o provedor devolve; webhook de pagamento verificado (seção F); estorno e troca de valor só no servidor (seção S). Evidência: busca no código e no log por padrão de número de cartão sem resultado; fluxo de pagamento capturado no proxy mostra o dado indo direto ao provedor. | P0 |
| Canal para reportar falha | Arquivo `security.txt` em `/.well-known/security.txt`, servido por HTTPS como texto, com `Contact` e `Expires` (menos de um ano à frente) obrigatórios e `Policy`, `Preferred-Languages` e `Canonical` quando houver (RFC 9116); o endereço de contato é monitorado por quem pode agir, responde em prazo escrito e não ameaça quem reporta de boa-fé; o que foi reportado entra como achado (seção R) e no histórico. Evidência: o arquivo publicado e um reporte de teste respondido dentro do prazo. | P1 |
| Saída de cliente | Fim de contrato, cancelamento ou pedido de exclusão de um tenant tem procedimento: exportação para o cliente quando contratado, prazo de carência escrito, depois eliminação em banco, armazenamento de objetos, cache, índice de busca, vetores, logs identificáveis (respeitadas as retenções legais), backups na medida em que o ciclo de backup permite, e nos operadores (seção P); o cliente recebe confirmação; o que não pode ser apagado ainda, e até quando, fica registrado. Evidência: eliminação de um tenant de teste conferida em cada local; modelo da confirmação enviada. | P1 |
| Consentimento de cookies e rastreadores | Cookie e rastreador não necessários ao funcionamento (analítica com perfil, publicidade, conteúdo embarcado de terceiro) só com consentimento livre, informado e inequívoco, desligados por padrão, com recusa tão fácil quanto o aceite no primeiro nível e escolha por finalidade no segundo; nada de caixa pré-marcada nem "continuar navegando é aceitar"; consentimento revogável no próprio site por meio tão simples quanto o de dar; cookie estritamente necessário (sessão, carrinho, segurança) não pede consentimento e está listado na política; registro do consentimento guardado, porque o ônus da prova é do controlador (LGPD, art. 8, § 2º). Evidência: nenhum cookie não necessário antes do aceite, conferido no DevTools; política de cookies publicada. (ANPD, Guia Orientativo de Cookies, 2022; LGPD art. 7, I e IX, art. 8) | P1 |
| Dependência sugerida por IA | Pacote, ação de CI, imagem ou extensão sugeridos por assistente de código só entram depois de confirmados no registro oficial, com nome exato, mantenedor, data de publicação, downloads e repositório correspondentes; nome parecido com pacote conhecido, pacote criado há pouco ou sem código-fonte público é recusado; a revisão da seção I (Pacotes novos) é obrigatória e registrada mesmo quando o agente instala sozinho. Evidência: registro de revisão de cada dependência nova com quem conferiu e onde. | P1 |
| Guarda de registros de acesso | Plataforma operada por pessoa jurídica, de forma organizada, profissional e com fins econômicos, guarda os registros de acesso à aplicação (data e hora de uso a partir de um endereço IP) por 6 meses, em sigilo e ambiente controlado (Marco Civil da Internet, Lei 12.965/2014, art. 15); não guarda registro de acesso a outras aplicações nem dado além da finalidade (art. 16); fornecimento só por ordem judicial, com procedimento escrito; prazo e campos conferidos com o inventário de logs (seção J) e com a retenção da seção H. Evidência: retenção configurada em 6 meses para o registro de acesso e procedimento de atendimento a ordem judicial. | P1 |
| Comunicação de incidente a pessoas | Modelo pronto de aviso a usuários, clientes e à ANPD para incidente com dado pessoal (LGPD, art. 48), com o que dizer, quem assina, por qual canal e em que prazo, ligado ao plano de incidentes (seção J) e à seção P; comunicação a cliente contratual segue o prazo do contrato; ninguém do time fala com imprensa ou público sem o responsável. Evidência: o modelo e o exercício de incidente em que ele foi preenchido. | P1 |

## L. Resultado da avaliação

Ao final, registrar:

- Plataforma e ambiente avaliados.
- Versão/commit/deploy testado.
- Data da avaliação e pessoa responsável.
- Controles conformes, não conformes e não aplicáveis.
- Achados ordenados por risco e impacto.
- Evidência sanitizada (sem tokens, cookies, senhas, chaves ou PII real).
- Correção, responsável, prazo e resultado do reteste.
- Riscos residuais aceitos e quem aprovou a exceção.

**Regra de aprovação:** P0 não conforme bloqueia release. P1 exige correção antes do release ou mitigação documentada e aceita. P2/P3 entram no plano de melhoria com responsável e prazo.

## Referências

- [OWASP Business Logic Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- [OWASP WSTG — Business Logic Testing](https://wstg.owasp.org/stable/4-Web_Application_Security_Testing/10-Business_Logic_Testing/)
- [RFC 9116 — security.txt](https://www.rfc-editor.org/rfc/rfc9116) — local, `Contact`, `Expires` e campos opcionais
- [Lei 12.965/2014 — Marco Civil da Internet](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm) — art. 15 e 16, guarda de registros de acesso a aplicações
- [Lei 13.709/2018 — LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) — art. 7, 8, 46 e 48
- [ANPD — Guia Orientativo: Cookies e Proteção de Dados Pessoais](https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf) — consentimento, banner e revogação
- [RFC 7208 — SPF](https://www.rfc-editor.org/rfc/rfc7208), [RFC 6376 — DKIM](https://www.rfc-editor.org/rfc/rfc6376), [RFC 7489 — DMARC](https://www.rfc-editor.org/rfc/rfc7489) — qualificador `-all`, limite de 10 consultas, seletor e rotação de chave, `p=reject`, `sp` e `rua`
- [RFC 8659 — CAA](https://www.rfc-editor.org/rfc/rfc8659), [RFC 5936 — AXFR](https://www.rfc-editor.org/rfc/rfc5936), [RFC 9364 — DNSSEC](https://www.rfc-editor.org/rfc/rfc9364)
- [RFC 8314 — Cleartext Considered Obsolete](https://www.rfc-editor.org/rfc/rfc8314) — POP3, IMAP e envio SMTP só com TLS
- [OpenSSH — sshd_config(5)](https://man.openbsd.org/sshd_config) — `PermitRootLogin`, `PasswordAuthentication` e demais opções
- [OWASP Network Segmentation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Network_Segmentation_Cheat_Sheet.html) — três zonas e política de firewall
- [OWASP Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) — socket do Docker, portas publicadas e firewall do host
- [Nmap — Reference Guide](https://nmap.org/book/man.html)
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) — quais eventos registrar, atributos, o que excluir, proteção e log injection
- [OWASP Application Logging Vocabulary Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html) — nomes padronizados de eventos de segurança
- [OWASP Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) — tratador central, mensagem genérica e o que vai só para o log
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) — Argon2id, scrypt, bcrypt, PBKDF2, salt, pepper e migração do fator de trabalho
- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) — AES e modos autenticados, CSPRNG por linguagem, UUID não é segredo, envelope de chaves
- [OWASP Key Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html) — ciclo de vida, criptoperíodos, rotação, escrow e destruição
- [OWASP Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) — versões, suites, 0-RTT, certificados, CAA, validade e renovação automática
- [OWASP Pinning Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Pinning_Cheat_Sheet.html) — quando fixar, chave pública da autoridade e pin reserva
- [RFC 8996 — Deprecating TLS 1.0 and TLS 1.1](https://datatracker.ietf.org/doc/html/rfc8996)
- [RFC 9106 — Argon2](https://www.rfc-editor.org/rfc/rfc9106.html) — parâmetros m, t e p
- [Next.js — Data Security](https://nextjs.org/docs/app/guides/data-security) — Server Actions/Server Functions e validação no servidor
- [Next.js — Authentication](https://nextjs.org/docs/app/guides/authentication)
- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) e [FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [Cloudflare — Post-Quantum Cryptography](https://developers.cloudflare.com/ssl/post-quantum-cryptography/) — negociação híbrida e diferença entre acordo de chaves e assinatura
- [OWASP Top 10:2025](https://top10.owasp.org/2025/pt-BR/0x00_2025-Introduction/)
- [OWASP API Security Top 10:2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP ASVS 5.0 — V6 Authentication](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x15-V6-Authentication.md) e [V7 Session Management](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md) — requisitos citados na seção C
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) — bloqueio por conta, enumeração, comparação em tempo constante
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) — entropia do token, prefixo `__Host-`, tempo ocioso e absoluto
- [OWASP ASVS 5.0 — V9 Self-contained Tokens](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x18-V9-Self-contained-Tokens.md) e [V10 OAuth and OIDC](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x19-V10-OAuth-and-OIDC.md) — requisitos citados na seção U
- [OWASP JSON Web Token Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) — algoritmos, confusão de chave e de emissor, revogação
- [OWASP OAuth 2.0 Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html) — PKCE, Implicit proibido, DPoP e mTLS; [RFC 9700 (OAuth 2.0 Security Best Current Practice)](https://www.rfc-editor.org/rfc/rfc9700.html)
- [OWASP ASVS 5.0 — V1 Encoding and Sanitization](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md), [V2 Validation and Business Logic](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md), [V3 Web Frontend Security](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x12-V3-Web-Frontend-Security.md), [V4 API and Web Service](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x13-V4-API-and-Web-Service.md), [V5 File Handling](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x14-V5-File-Handling.md), [V13 Configuration](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md), [V14 Data Protection](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x23-V14-Data-Protection.md) e [V15 Secure Coding and Architecture](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md) — requisitos citados nas seções F e G
- [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), [Unvalidated Redirects and Forwards Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) e [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [OWASP Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) e [Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- [OWASP Web Security Testing Guide](https://wstg.owasp.org/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [PostgreSQL — Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html), [CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html), [CREATE VIEW (security_invoker)](https://www.postgresql.org/docs/current/sql-createview.html), [CREATE FUNCTION (Writing SECURITY DEFINER Functions Safely)](https://www.postgresql.org/docs/current/sql-createfunction.html), [The pg_hba.conf File](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html), [libpq SSL Support](https://www.postgresql.org/docs/current/libpq-ssl.html), [Schemas (public schema e CREATE)](https://www.postgresql.org/docs/current/ddl-schemas.html) — lidos na fonte do manual (versão 17) em 31/12/2026
- [pgAudit](https://www.pgaudit.org/) e [pgTAP](https://pgtap.org/) — auditoria e teste de políticas
- [Supabase API Keys](https://supabase.com/docs/guides/getting-started/api-keys)
- [Supabase Vault](https://supabase.com/docs/guides/database/vault)
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) — cofres, rotação, segredos dinâmicos, menor privilégio por segredo
- [Supabase — Connect to your database](https://supabase.com/docs/guides/database/connecting-to-postgres) — modos de pool e prepared statements
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- OWASP Top 10 for Agentic Applications 2026 (OWASP GenAI Security Project, 9/12/2025) — [página oficial](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/); PDF bloqueado a acesso automatizado
- [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) — página oficial, edição de 3/8/2026
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10) — página oficial, beta
- [OWASP API Security Top 10 2023](https://owasp.org/API-Security/editions/2023/fr/0x00-toc/) — edição oficial
- [Azure Architecture Center — Cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/) — filas, retry, disjuntor, saga
- [Gobuster](https://github.com/OJ/gobuster) — repositório oficial, licença Apache 2.0
- [Burp Suite Community Edition](https://portswigger.net/burp/communitydownload) e [Professional](https://portswigger.net/burp) — PortSwigger
- [ZAP](https://www.zaproxy.org/) e [mapa Burp → ZAP](https://www.zaproxy.org/docs/burp-to-zap-feature-map/) — projeto oficial
- [TestSprite](https://www.testsprite.com/) e [documentação do MCP](https://docs.testsprite.com/mcp/getting-started/overview) — fornecedor
- Resolução CD/ANPD nº 15/2024 — Regulamento de Comunicação de Incidente de Segurança (consultada por resumos; ver nota na seção P)
- Lei nº 13.709/2018 (LGPD)

Revisão de 31/12/2026 (reescrita, etapa 10, fechamento): seção "O que não se aplica, e por quê" com os 51 requisitos do ASVS 5.0 fora da Matriz, agrupados, com motivo e condição de entrada; conferência final do mapa de cobertura (`docs/mapa-cobertura-asvs-wstg.md`, seção 8): dos 238 requisitos marcados como Falta ou Parcial em 29/12, 229 resolvidos com linha e critério e 9 justificados como L3 fora do nível-alvo, com a condição que os faz entrar; quadro refeito com as seções novas. A reescrita começou em 29/12/2026 (mapa e decisão) e terminou em 31/12/2026, em dez etapas; a Matriz passou de 246 para 381 controles, com os IDs antigos preservados.

Revisão de 31/12/2026 (reescrita, etapa 9): ajustes com referência ao ASVS 5.0 nas seções A (comunicações e serviços externos; componentes de risco e funcionalidade perigosa), D (regras por campo; mudança de permissão vale na hora; atributos de contexto; permissão do sujeito, não do intermediário; teste automático por papel), I (título sem nome de produto; WAF e anti-robô com critério, anti-robô sobe a P1; prazo de correção por risco; dependência do repositório esperado; sem credencial padrão; superfície do servidor web), O (cache só do tipo esperado; custo de consulta cara), S (aprovação por mais de uma pessoa; tempo humano realista) e T (frentes T-18 a T-21: tokens e login federado, redes, pessoas e continuidade, detecção); tabela de cobertura por capítulo do ASVS 5.0 em "Cobertura por referência".

Revisão de 31/12/2026 (reescrita, etapa 8): seção nova W (Pessoas, contas e continuidade), que vale para toda plataforma, com 13 controles: recuperação de conta pelo suporte, phishing de administrador, máquina de quem desenvolve, repositório protegido, ponto único de falha, fornecedor que falha, pagamento sem dado de cartão, canal para reportar falha (security.txt), saída de cliente, consentimento de cookies, dependência sugerida por IA, guarda de registros de acesso (Marco Civil, art. 15, confirmado na fonte oficial) e comunicação de incidente a pessoas; na seção R, um teste de pessoas e contas. Fontes: ASVS 5.0 V6, RFC 9116, Marco Civil, LGPD e Guia de Cookies da ANPD.

Revisão de 31/12/2026 (reescrita, etapa 7): seção nova V (Redes e protocolos), que vale para toda plataforma, com 14 controles: inventário de portas conferido por varredura, protocolo sem cifra proibido, SSH, banco e painel sem porta pública, DNS (AXFR, registros órfãos, CAA, DNSSEC), e-mail do domínio (SPF, DKIM, DMARC), origem escondida atrás da borda, firewall como código, saída controlada, relógio, segmentação, protocolos de rede corporativa com "não se aplica, com motivo", captura de tráfego em laboratório e serviço de terceiro na rede; na seção R, um teste de rede. Fontes: RFCs de SPF, DKIM, DMARC, CAA, AXFR, DNSSEC e e-mail sem texto claro, manual do OpenSSH e OWASP Cheat Sheets de segmentação e Docker.

Revisão de 31/12/2026 (reescrita, etapa 6): seção J com introdução e três linhas reescritas com critério (Logs de segurança com catálogo de eventos e nomes da OWASP, Alertas com regra por classe de ataque e tempo de detecção, Integridade dos logs); oito controles novos, J-10 a J-17 (inventário de logs, metadados mínimos, relógio e UTC, log em sistema separado, log injection, tratador de último recurso, iscas, ataque sem alerta reprova); na seção R, um teste de detecção. Fontes: ASVS 5.0 V16 e OWASP Logging, Logging Vocabulary e Error Handling Cheat Sheets.

Revisão de 31/12/2026 (reescrita, etapa 5): seção H com introdução e cinco linhas reescritas com critério (TLS em trânsito por trecho e versões, Hash de senha como regra única com os parâmetros mínimos da OWASP e migração, Dados sensíveis com lista fechada e cifra de aplicação, Criptografia em repouso, Gestão de chaves); nove controles novos, H-16 a H-24 (mínimo de 128 bits, cifra autenticada, só hash aprovado, valor não adivinhável, derivação de chave a partir de senha, falha criptográfica sem vazar, certificados, certificado interno ou fixado, classificação do dado sensível); a linha Hash de senha da seção C aponta para H; na seção R, um teste de criptografia. Fontes: ASVS 5.0 V11 e V14 e OWASP Cheat Sheets de senha, armazenamento criptográfico, chaves, TLS e pinning.

Revisão de 31/12/2026 (reescrita, etapa 4): seção E renomeada para "Banco de dados (Postgres)" e escrita para PostgreSQL em qualquer hospedagem, com o que é de provedor em nota; seis linhas ganharam critério (RLS habilitada e forçada com teste por tabela, funções definer e views, armazenamento de objetos, consultas, usuário da aplicação, backup) e dez controles novos, E-14 a E-23 (TLS verificado, quem conecta de onde, schema public, identidade da sessão nas políticas, política anônima e papel padrão, tempo real segue a RLS, extensões, auditoria, migrações reproduzem o banco, dado sensível no banco); na seção R, um teste de banco. Fonte: manual do PostgreSQL 17.

Revisão de 31/12/2026 (reescrita, etapa 3): seções F e G reescritas contra o ASVS 5.0 (V1 a V5, V13, V14 e V15) e as cheat sheets da OWASP. Em F, sete linhas ganharam critério (validação de entrada, injeção, rate limit com P0 em autenticação, CORS, erros, timeout e payload, endpoints esquecidos) e treze controles novos, F-19 a F-31 (redirecionamento aberto, cabeçalho Host, cabeçalhos de intermediário, outras injeções, request smuggling, métodos HTTP, tipos e parsers, WebSocket, consultas caras, abuso de envio, comunicação de saída, cache e rastreadores, resposta que não renderiza). Em G, cinco linhas ganharam critério (XSS, CSRF, security headers com valores, HTTPS, uploads) e quatro controles novos, G-09 a G-12 (postMessage e XSSI, SRI, hostnames separados, recursos do navegador). Na seção R, quatro testes: CORS e limite de taxa, injeções além de SQL, arquivos e tempo real, cache, métodos e integrações.

Revisão de 31/12/2026 (reescrita, etapa 2): seção nova U, tokens, OAuth e identidade federada, com 21 controles em quatro blocos (tokens autocontidos, plataforma como cliente OAuth/OIDC, API como servidor de recursos e credenciais de máquina, exigências do provedor de identidade), a partir do ASVS 5.0 V9 e V10 e das cheat sheets de JWT e OAuth 2.0 da OWASP; ativação pela arquitetura; na seção R, dois testes (forja de JWT, fluxo OAuth/OIDC); A07, API2 e MCP07 passam a apontar também para U.

Revisão de 31/12/2026 (reescrita, etapa 1): seção C reescrita contra o ASVS 5.0 V6 e V7; seis linhas ganharam critério verificável (caminhos de autenticação, MFA obrigatório para perfil privilegiado, atributos do cookie, tempos de sessão, proteção de tentativas em P0, lista de operações com reautenticação) e catorze controles novos, C-11 a C-24 (política de senha, senha vazada, troca de credencial, recuperação, código de uso único, fatores fracos, conta padrão, verificação no cadastro, token de sessão, encerramento de sessões, sessões simultâneas, provedor externo, dado fora da URL, comparação em tempo constante); na seção R, três testes de autenticação e sessão.

Revisão de 12/12/2026 (teste de bloqueio do agente): na seção B.1, B1-11 obrigatório antes de dado real e seis controles novos, B1-13 a B1-18 (roteiro executável do teste, segredo fora do alcance do processo, conectores da conta, gancho contra exfiltração, repetição do teste e isolamento do agente), a partir de um teste real em que a trava passava nos testes unitários e falhava na sessão.

Revisão de 03/12/2026: seção S (integridade de regras e fluxos de negócio) e seção T (plano de evolução e regras para não confundir observação com conformidade); na seção H, inventário criptográfico e controles de migração pós-quântica; na seção R, TLS/PQC por trecho; hash de senha, Server Actions e exposição em respostas RSC detalhados em C, F e G.

Revisão de 30/11/2026 (ambientes): na seção B, quatro controles de ambientes local, dev e produção, e de conta de máquina por máquina.

Revisão de 30/11/2026: na seção K, identidade de IA e acesso a humano, escopo do agente no WhatsApp, modelo reserva e tetos, retenção de conversa; contexto oculto alinhado ao LLM08:2026.

Revisão de 12/11/2026: acrescentadas as seções M, N, O, P e Q, o mapa de cobertura e linhas novas em A, E, F, I, J e K. Os controles das seções M, N, O e Q são critério de desenho derivado das referências acima, não transcrição de uma norma.
