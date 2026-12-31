# Matriz de Segurança — <nome da plataforma>

> Gerado por `scripts/gerar_modelo.py` a partir de `matriz-de-seguranca.md` do repositório
> [matriz-seguranca](https://github.com/mathpr9-code/matriz-seguranca). Copie para
> `docs/seguranca/matriz.md` da plataforma. O como verificar de cada controle está na matriz
> completa; aqui ficam só o status e a prova. Nunca registrar valor de token, cookie, senha,
> chave ou dado pessoal real.

| Campo | Valor |
| --- | --- |
| Plataforma | <nome> |
| Versão da matriz | <commit do matriz-seguranca usado> |
| Ambiente avaliado | <staging / produção> |
| Build ou commit avaliado | <hash> |
| Revisor de segurança | <nome>, em sessão separada da construção |
| Última revisão | <AAAA-MM-DD> (`docs/seguranca/revisoes/`) |

Status: Não avaliado · Em andamento · Conforme · Não conforme · Não aplicável.
Prioridade: P0 bloqueia a publicação; P1 corrigido antes do release ou mitigado por escrito;
P2 e P3 no plano de melhoria. A coluna Evidência aponta o arquivo em
`docs/seguranca/evidencias/` (formato em `modelos/evidencia.md`).

## Seções ativadas

A a J valem sempre. As outras entram pela arquitetura (canvas e ADR). Seção que não se aplica
fica marcada com o motivo.

| Seção | Ativada | Por quê (peça do canvas ou ADR) |
| --- | --- | --- |
| A · Governança e desenho seguro | Sim | Vale para toda plataforma |
| B · Chaves, credenciais e secrets | Sim | Vale para toda plataforma |
| B.1 · Agentes de desenvolvimento e acesso a arquivos locais | Sim | Vale para toda plataforma |
| C · Identidade, autenticação e sessão | Sim | Vale para toda plataforma |
| D · Autorização, papéis e multi-tenancy | Sim | Vale para toda plataforma |
| E · Banco de dados (Postgres) | Sim | Vale para toda plataforma |
| F · APIs, entradas e respostas | Sim | Vale para toda plataforma |
| G · Frontend, navegador e cookies | Sim | Vale para toda plataforma |
| H · Criptografia e privacidade | Sim | Vale para toda plataforma |
| I · Infraestrutura, borda e cadeia de suprimentos | Sim | Vale para toda plataforma |
| J · Operação, monitoramento e recuperação | Sim | Vale para toda plataforma |
| K · AI Security (quando houver IA) | <sim / não> | Obrigatória quando a plataforma tem IA |
| M · Arquitetura assíncrona, filas e jobs | <sim / não> | Obrigatória quando há fila, jobs ou agendador |
| N · Comunicação entre serviços e módulos | <sim / não> | Obrigatória quando há mais de um serviço, ou módulo com dado sensível |
| O · Cache, pool de conexões e tratamento de dados | <sim / não> | Obrigatória quando há pool de conexões, cache, importação ou exportação |
| P · LGPD e direitos do titular | <sim / não> | Obrigatória quando há dado pessoal |
| Q · Acesso administrativo, suporte e operação privilegiada | <sim / não> | Obrigatória quando há painel administrativo ou acesso de suporte |
| R · Testes ofensivos internos | <sim / não> | Obrigatória quando há deploy público, ou mudança de autenticação, API, domínio ou storage |
| S · Integridade de regras e fluxos de negócio | <sim / não> | Obrigatória quando há fluxo de negócio que muda estado, dinheiro, estoque, reserva, permissão ou aprovação |
| U · Tokens, OAuth e identidade federada | <sim / não> | Obrigatória quando há JWT, login com provedor externo (OAuth/OIDC), API consumida por terceiro com token, ou a plataforma é provedor de identidade |
| V · Redes e protocolos | Sim | Vale para toda plataforma |
| W · Pessoas, contas e continuidade | Sim | Vale para toda plataforma |
| T · Plano de evolução da revisão | <sim / não> | Primeira revisão ou reavaliação com pendências |

## A. Governança e desenho seguro

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-01 | Escopo e ativos | P1 | Não avaliado |  |  |  |  |
| A-02 | Modelo de ameaças | P1 | Não avaliado |  |  |  |  |
| A-03 | Classificação de dados | P1 | Não avaliado |  |  |  |  |
| A-04 | Menor privilégio | P0 | Não avaliado |  |  |  |  |
| A-05 | Separação de ambientes | P1 | Não avaliado |  |  |  |  |
| A-06 | Secure by design | P1 | Não avaliado |  |  |  |  |
| A-07 | Decisões de arquitetura | P1 | Não avaliado |  |  |  |  |
| A-08 | Fronteiras de confiança | P1 | Não avaliado |  |  |  |  |
| A-09 | Suíte de erros | P1 | Não avaliado |  |  |  |  |
| A-10 | Revisão assinada | P0 | Não avaliado |  |  |  |  |
| A-11 | Comunicações e serviços externos | P1 | Não avaliado |  |  |  |  |
| A-12 | Componentes de risco e funcionalidade perigosa | P1 | Não avaliado |  |  |  |  |

## B. Chaves, credenciais e secrets

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-01 | API keys no frontend | P0 | Não avaliado |  |  |  |  |
| B-02 | Segredos no Git | P0 | Não avaliado |  |  |  |  |
| B-03 | Rotação após vazamento | P0 | Não avaliado |  |  |  |  |
| B-04 | Vault/Secret Manager | P1 | Não avaliado |  |  |  |  |
| B-05 | Separação de chaves | P1 | Não avaliado |  |  |  |  |
| B-06 | Ambientes e escopos | P1 | Não avaliado |  |  |  |  |
| B-07 | Credenciais de CI/CD | P1 | Não avaliado |  |  |  |  |
| B-08 | Inventário e expiração | P2 | Não avaliado |  |  |  |  |
| B-09 | Cofre por componente | P1 | Não avaliado |  |  |  |  |
| B-10 | Segredo raiz do cofre | P0 | Não avaliado |  |  |  |  |
| B-11 | Acesso por segredo | P1 | Não avaliado |  |  |  |  |
| B-12 | Auditoria de leitura | P1 | Não avaliado |  |  |  |  |
| B-13 | Rotação | P1 | Não avaliado |  |  |  |  |
| B-14 | Uma chave por uso | P1 | Não avaliado |  |  |  |  |
| B-15 | Escopo e restrição da chave | P1 | Não avaliado |  |  |  |  |
| B-16 | Teto de gasto | P1 | Não avaliado |  |  |  |  |
| B-17 | Chamada a terceiro pelo backend | P0 | Não avaliado |  |  |  |  |
| B-18 | Chave fornecida pelo cliente | P0 | Não avaliado |  |  |  |  |
| B-19 | Chaves órfãs | P2 | Não avaliado |  |  |  |  |
| B-20 | Chave de criptografia do orquestrador | P0 | Não avaliado |  |  |  |  |
| B-21 | Segredo fora de ferramenta de notas | P0 | Não avaliado |  |  |  |  |
| B-22 | .env cifrado | P0 | Não avaliado |  |  |  |  |
| B-23 | Um arquivo e uma chave por ambiente | P1 | Não avaliado |  |  |  |  |
| B-24 | Banco de produção fora do dev | P0 | Não avaliado |  |  |  |  |
| B-25 | Conta de máquina por máquina | P1 | Não avaliado |  |  |  |  |
| B-26 | Leitura de produção a partir do dev | P2 | Não avaliado |  |  |  |  |

## B.1. Agentes de desenvolvimento e acesso a arquivos locais

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B1-01 | Inventário de capacidades | P1 | Não avaliado |  |  |  |  |
| B1-02 | Sandbox e permissões | P0 | Não avaliado |  |  |  |  |
| B1-03 | Acesso a .env | P0 | Não avaliado |  |  |  |  |
| B1-04 | Diretórios sensíveis | P0 | Não avaliado |  |  |  |  |
| B1-05 | Segredos fora do workspace | P1 | Não avaliado |  |  |  |  |
| B1-06 | Credenciais de dev/staging | P0 | Não avaliado |  |  |  |  |
| B1-07 | Instruções do projeto | P1 | Não avaliado |  |  |  |  |
| B1-08 | Saída e exfiltração | P0 | Não avaliado |  |  |  |  |
| B1-09 | Secret scanning pós-agente | P1 | Não avaliado |  |  |  |  |
| B1-10 | Aprovação de ações | P1 | Não avaliado |  |  |  |  |
| B1-11 | Teste de bloqueio | P0 | Não avaliado |  |  |  |  |
| B1-12 | Resposta a exposição | P0 | Não avaliado |  |  |  |  |
| B1-13 | Roteiro do teste de bloqueio | P0 | Não avaliado |  |  |  |  |
| B1-14 | Segredo fora do alcance do processo | P0 | Não avaliado |  |  |  |  |
| B1-15 | Conectores da conta | P1 | Não avaliado |  |  |  |  |
| B1-16 | Gancho contra exfiltração | P1 | Não avaliado |  |  |  |  |
| B1-17 | Repetição do teste | P0 | Não avaliado |  |  |  |  |
| B1-18 | Isolamento do agente | P1 | Não avaliado |  |  |  |  |

## C. Identidade, autenticação e sessão

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | Autenticação server-side | P0 | Não avaliado |  |  |  |  |
| C-02 | Autorização server-side | P0 | Não avaliado |  |  |  |  |
| C-03 | Login e caminhos de autenticação | P1 | Não avaliado |  |  |  |  |
| C-04 | MFA/passkeys | P0 para perfil privilegiado; P1 nos demais | Não avaliado |  |  |  |  |
| C-05 | Hash de senha | P0 | Não avaliado |  |  |  |  |
| C-06 | Cookies | P1 | Não avaliado |  |  |  |  |
| C-07 | Ciclo de sessão | P1 | Não avaliado |  |  |  |  |
| C-08 | "Lembrar-me" | P1 | Não avaliado |  |  |  |  |
| C-09 | Proteção de tentativas | P0 | Não avaliado |  |  |  |  |
| C-10 | Reautenticação | P1 | Não avaliado |  |  |  |  |
| C-11 | Política de senha | P1 | Não avaliado |  |  |  |  |
| C-12 | Senha vazada e palavras do contexto | P1 | Não avaliado |  |  |  |  |
| C-13 | Troca de credencial | P1 | Não avaliado |  |  |  |  |
| C-14 | Recuperação de senha | P1 | Não avaliado |  |  |  |  |
| C-15 | Código de uso único | P1 | Não avaliado |  |  |  |  |
| C-16 | Fatores fracos | P1 | Não avaliado |  |  |  |  |
| C-17 | Sem conta padrão | P0 | Não avaliado |  |  |  |  |
| C-18 | Verificação no cadastro | P1 | Não avaliado |  |  |  |  |
| C-19 | Token de sessão | P0 | Não avaliado |  |  |  |  |
| C-20 | Encerramento de sessões | P1 | Não avaliado |  |  |  |  |
| C-21 | Sessões simultâneas | P2 | Não avaliado |  |  |  |  |
| C-22 | Sessão com provedor externo | P1 | Não avaliado |  |  |  |  |
| C-23 | Dado sensível fora da URL | P0 | Não avaliado |  |  |  |  |
| C-24 | Comparação em tempo constante | P1 | Não avaliado |  |  |  |  |

## D. Autorização, papéis e multi-tenancy

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | RBAC/ABAC | P1 | Não avaliado |  |  |  |  |
| D-02 | Isolamento por tenant | P0 | Não avaliado |  |  |  |  |
| D-03 | BOLA/IDOR | P0 | Não avaliado |  |  |  |  |
| D-04 | BFLA | P0 | Não avaliado |  |  |  |  |
| D-05 | BOPLA / Mass Assignment | P0 | Não avaliado |  |  |  |  |
| D-06 | Negação por padrão | P0 | Não avaliado |  |  |  |  |
| D-07 | Revogação de acesso | P1 | Não avaliado |  |  |  |  |
| D-08 | Mudança de permissão vale na hora | P0 | Não avaliado |  |  |  |  |
| D-09 | Atributos de contexto na decisão | P2 | Não avaliado |  |  |  |  |
| D-10 | Permissão do sujeito, não do intermediário | P0 | Não avaliado |  |  |  |  |
| D-11 | Teste automático por papel | P0 | Não avaliado |  |  |  |  |

## E. Banco de dados (Postgres)

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-01 | RLS habilitada | P0 | Não avaliado |  |  |  |  |
| E-02 | Policies por operação | P0 | Não avaliado |  |  |  |  |
| E-03 | USING / WITH CHECK | P0 | Não avaliado |  |  |  |  |
| E-04 | Roles e grants | P1 | Não avaliado |  |  |  |  |
| E-05 | RPC, views e funções | P0 | Não avaliado |  |  |  |  |
| E-06 | Armazenamento de objetos | P1 | Não avaliado |  |  |  |  |
| E-07 | Consultas | P0 | Não avaliado |  |  |  |  |
| E-08 | Backup e restore | P1 | Não avaliado |  |  |  |  |
| E-09 | Contexto de tenant com pool | P0 | Não avaliado |  |  |  |  |
| E-10 | Usuário de banco da aplicação | P0 | Não avaliado |  |  |  |  |
| E-11 | Limites de consulta | P1 | Não avaliado |  |  |  |  |
| E-12 | Migrações | P1 | Não avaliado |  |  |  |  |
| E-13 | Recuperação em ponto no tempo | P2 | Não avaliado |  |  |  |  |
| E-14 | Conexão só com TLS verificado | P0 | Não avaliado |  |  |  |  |
| E-15 | Quem conecta de onde | P0 | Não avaliado |  |  |  |  |
| E-16 | Schema `public` e privilégios | P1 | Não avaliado |  |  |  |  |
| E-17 | Identidade da sessão nas políticas | P0 | Não avaliado |  |  |  |  |
| E-18 | Política anônima e papel padrão | P0 | Não avaliado |  |  |  |  |
| E-19 | Tempo real segue a RLS | P0 | Não avaliado |  |  |  |  |
| E-20 | Extensões | P1 | Não avaliado |  |  |  |  |
| E-21 | Auditoria do banco | P1 | Não avaliado |  |  |  |  |
| E-22 | Migrações reproduzem o banco | P1 | Não avaliado |  |  |  |  |
| E-23 | Dado sensível no banco | P1 | Não avaliado |  |  |  |  |

## F. APIs, entradas e respostas

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | Inventário de endpoints | P1 | Não avaliado |  |  |  |  |
| F-02 | Server Actions/Server Functions e handlers | P0 | Não avaliado |  |  |  |  |
| F-03 | Validação de entrada | P0 | Não avaliado |  |  |  |  |
| F-04 | Mass assignment | P0 | Não avaliado |  |  |  |  |
| F-05 | Resposta minimizada | P1 | Não avaliado |  |  |  |  |
| F-06 | SQL/command injection | P0 | Não avaliado |  |  |  |  |
| F-07 | Rate limit e quotas | P1; P0 em login, cadastro, reset, código de uso único, envio de mensagem e rota cara | Não avaliado |  |  |  |  |
| F-08 | CORS | P1 | Não avaliado |  |  |  |  |
| F-09 | Webhooks | P1 | Não avaliado |  |  |  |  |
| F-10 | Erros | P1 | Não avaliado |  |  |  |  |
| F-11 | Timeout e payload | P1 | Não avaliado |  |  |  |  |
| F-12 | Idempotência | P2 | Não avaliado |  |  |  |  |
| F-13 | SSRF | P0 | Não avaliado |  |  |  |  |
| F-14 | Fluxos de negócio sensíveis | P1 | Não avaliado |  |  |  |  |
| F-15 | Consumo de APIs de terceiros | P1 | Não avaliado |  |  |  |  |
| F-16 | Versões antigas e endpoints esquecidos | P1 | Não avaliado |  |  |  |  |
| F-17 | Falha fechada | P0 | Não avaliado |  |  |  |  |
| F-18 | Desserialização e caminho de arquivo | P1 | Não avaliado |  |  |  |  |
| F-19 | Redirecionamento aberto | P1 | Não avaliado |  |  |  |  |
| F-20 | Cabeçalho Host e URL absoluta | P1 | Não avaliado |  |  |  |  |
| F-21 | Cabeçalhos de intermediário | P1 | Não avaliado |  |  |  |  |
| F-22 | Outras injeções | P0 | Não avaliado |  |  |  |  |
| F-23 | Request smuggling e framing HTTP | P2 (P1 com proxy ou balanceador próprio) | Não avaliado |  |  |  |  |
| F-24 | Métodos HTTP e ação sensível | P1 | Não avaliado |  |  |  |  |
| F-25 | Tipos e parsers | P2 | Não avaliado |  |  |  |  |
| F-26 | WebSocket e tempo real | P0 | Não avaliado |  |  |  |  |
| F-27 | Consultas caras e GraphQL | P1 | Não avaliado |  |  |  |  |
| F-28 | Abuso de envio | P1 | Não avaliado |  |  |  |  |
| F-29 | Comunicação de saída | P1 | Não avaliado |  |  |  |  |
| F-30 | Dado sensível, cache e rastreadores | P1 | Não avaliado |  |  |  |  |
| F-31 | Resposta não renderiza como página | P1 | Não avaliado |  |  |  |  |

## G. Frontend, navegador e cookies

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G-01 | DevTools / Network | P1 | Não avaliado |  |  |  |  |
| G-02 | XSS | P0 | Não avaliado |  |  |  |  |
| G-03 | CSRF | P1 | Não avaliado |  |  |  |  |
| G-04 | Local/session storage | P1 | Não avaliado |  |  |  |  |
| G-05 | Source maps | P2 | Não avaliado |  |  |  |  |
| G-06 | Security headers | P1 | Não avaliado |  |  |  |  |
| G-07 | HTTPS | P0 | Não avaliado |  |  |  |  |
| G-08 | Uploads | P1 | Não avaliado |  |  |  |  |
| G-09 | postMessage, JSONP e XSSI | P2 (P1 com iframe, widget ou integração embutida) | Não avaliado |  |  |  |  |
| G-10 | Recursos externos e SRI | P1 | Não avaliado |  |  |  |  |
| G-11 | Hostnames separados | P1 | Não avaliado |  |  |  |  |
| G-12 | Recursos exigidos do navegador | P3 | Não avaliado |  |  |  |  |

## H. Criptografia e privacidade

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H-01 | TLS em trânsito | P0 | Não avaliado |  |  |  |  |
| H-02 | Criptografia em repouso | P1 | Não avaliado |  |  |  |  |
| H-03 | Hash de senha | P0 | Não avaliado |  |  |  |  |
| H-04 | Dados sensíveis | P1 | Não avaliado |  |  |  |  |
| H-05 | Gestão de chaves | P1 | Não avaliado |  |  |  |  |
| H-06 | Pseudonimização/anonimização | P1 | Não avaliado |  |  |  |  |
| H-07 | Logs e PII | P1 | Não avaliado |  |  |  |  |
| H-08 | Retenção e descarte | P2 | Não avaliado |  |  |  |  |
| H-09 | Assinaturas e integridade | P1 | Não avaliado |  |  |  |  |
| H-10 | Inventário criptográfico (CBOM) | P1 | Não avaliado |  |  |  |  |
| H-11 | Prioridade de migração PQC | P1 | Não avaliado |  |  |  |  |
| H-12 | Acordo de chaves pós-quântico por trecho | P2 (P1 para dado com longa exigência de sigilo ou requisito contratual/regulatório) | Não avaliado |  |  |  |  |
| H-13 | Assinaturas e autenticação pós-quânticas | P2 (P1 quando a autenticidade precisa resistir a adversário quântico futuro) | Não avaliado |  |  |  |  |
| H-14 | Criptografia em repouso e proteção de chaves | P1 | Não avaliado |  |  |  |  |
| H-15 | Agilidade criptográfica e proteção contra downgrade | P1 | Não avaliado |  |  |  |  |
| H-16 | Mínimo de 128 bits de segurança | P1 | Não avaliado |  |  |  |  |
| H-17 | Cifra autenticada, sem ECB nem padding fraco | P0 | Não avaliado |  |  |  |  |
| H-18 | Só hash aprovado | P0 | Não avaliado |  |  |  |  |
| H-19 | Valor não adivinhável | P0 | Não avaliado |  |  |  |  |
| H-20 | Derivação de chave a partir de senha | P1 | Não avaliado |  |  |  |  |
| H-21 | Falha criptográfica sem vazar | P1 | Não avaliado |  |  |  |  |
| H-22 | Certificados: emissão, renovação e revogação | P1 | Não avaliado |  |  |  |  |
| H-23 | Certificado interno confiável ou fixado | P1 | Não avaliado |  |  |  |  |
| H-24 | Classificação do dado sensível | P1 | Não avaliado |  |  |  |  |

## I. Infraestrutura, borda e cadeia de suprimentos

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I-01 | WAF | P1 | Não avaliado |  |  |  |  |
| I-02 | Anti-robô | P1 | Não avaliado |  |  |  |  |
| I-03 | Rate limiting na borda | P1 | Não avaliado |  |  |  |  |
| I-04 | Firewall e portas | P1 | Não avaliado |  |  |  |  |
| I-05 | Administração | P0 | Não avaliado |  |  |  |  |
| I-06 | Servidor próprio de deploy | P0 | Não avaliado |  |  |  |  |
| I-07 | Volta de versão | P1 | Não avaliado |  |  |  |  |
| I-08 | Ambientes de preview | P1 | Não avaliado |  |  |  |  |
| I-09 | Dependências | P1 | Não avaliado |  |  |  |  |
| I-10 | SAST e secret scanning | P1 | Não avaliado |  |  |  |  |
| I-11 | CI/CD | P1 | Não avaliado |  |  |  |  |
| I-12 | Docker/servidor | P2 | Não avaliado |  |  |  |  |
| I-13 | Versões fixadas e inventário | P1 | Não avaliado |  |  |  |  |
| I-14 | Origem do que é publicado | P1 | Não avaliado |  |  |  |  |
| I-15 | Pacotes novos | P1 | Não avaliado |  |  |  |  |
| I-16 | Configuração como código | P2 | Não avaliado |  |  |  |  |
| I-17 | Prazo de correção por risco | P1 | Não avaliado |  |  |  |  |
| I-18 | Dependência do repositório esperado | P1 | Não avaliado |  |  |  |  |
| I-19 | Sem credencial padrão | P0 | Não avaliado |  |  |  |  |
| I-20 | Superfície do servidor web | P1 | Não avaliado |  |  |  |  |

## J. Operação, monitoramento e recuperação

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J-01 | Logs de segurança | P1 | Não avaliado |  |  |  |  |
| J-02 | Alertas | P1 | Não avaliado |  |  |  |  |
| J-03 | Integridade dos logs | P1 | Não avaliado |  |  |  |  |
| J-04 | Plano de incidentes | P1 | Não avaliado |  |  |  |  |
| J-05 | Backup/restore | P1 | Não avaliado |  |  |  |  |
| J-06 | Atualizações | P1 | Não avaliado |  |  |  |  |
| J-07 | Revisão periódica | P2 | Não avaliado |  |  |  |  |
| J-08 | Exercício de incidente | P2 | Não avaliado |  |  |  |  |
| J-09 | Saúde e dependências | P1 | Não avaliado |  |  |  |  |
| J-10 | Inventário de logs | P1 | Não avaliado |  |  |  |  |
| J-11 | Metadados mínimos em todo registro | P1 | Não avaliado |  |  |  |  |
| J-12 | Relógio sincronizado e hora em UTC | P2 | Não avaliado |  |  |  |  |
| J-13 | Log em sistema separado | P1 | Não avaliado |  |  |  |  |
| J-14 | Log injection | P1 | Não avaliado |  |  |  |  |
| J-15 | Tratador de último recurso | P1 | Não avaliado |  |  |  |  |
| J-16 | Iscas | P2 | Não avaliado |  |  |  |  |
| J-17 | Ataque sem alerta reprova | P1 | Não avaliado |  |  |  |  |

## K. AI Security (quando houver IA)

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| K-01 | Prompt Injection | P1 | Não avaliado |  |  |  |  |
| K-02 | Data leakage | P0 | Não avaliado |  |  |  |  |
| K-03 | Tool authorization | P0 | Não avaliado |  |  |  |  |
| K-04 | Excessive agency | P1 | Não avaliado |  |  |  |  |
| K-05 | Output handling | P1 | Não avaliado |  |  |  |  |
| K-06 | RAG access control | P0 | Não avaliado |  |  |  |  |
| K-07 | Cost/DoS | P1 | Não avaliado |  |  |  |  |
| K-08 | Evals de segurança | P1 | Não avaliado |  |  |  |  |
| K-09 | Vazamento de prompt de sistema | P1 | Não avaliado |  |  |  |  |
| K-10 | Identidade de IA e acesso a humano | P0 em cliente regulado; P1 nos demais | Não avaliado |  |  |  |  |
| K-11 | Escopo do agente no WhatsApp | P1 | Não avaliado |  |  |  |  |
| K-12 | Modelo reserva e tetos de consumo | P1 | Não avaliado |  |  |  |  |
| K-13 | Retenção de conversa, áudio e trace | P1 | Não avaliado |  |  |  |  |
| K-14 | Vetores e embeddings | P0 | Não avaliado |  |  |  |  |
| K-15 | Memória e base de conhecimento | P1 | Não avaliado |  |  |  |  |
| K-16 | Cadeia de suprimentos de modelos | P1 | Não avaliado |  |  |  |  |
| K-17 | Resposta sem suporte | P1 | Não avaliado |  |  |  |  |
| K-18 | Agentes com ação | P0 | Não avaliado |  |  |  |  |
| K-19 | Menor agência | P1 | Não avaliado |  |  |  |  |
| K-20 | Identidade e credencial do agente | P0 | Não avaliado |  |  |  |  |
| K-21 | Execução de código gerado | P0 | Não avaliado |  |  |  |  |
| K-22 | Comunicação entre agentes | P1 | Não avaliado |  |  |  |  |
| K-23 | Falha em cascata | P1 | Não avaliado |  |  |  |  |
| K-24 | Confiança humana na saída do agente | P1 | Não avaliado |  |  |  |  |
| K-25 | Agente fora do objetivo | P1 | Não avaliado |  |  |  |  |
| K-26 | Objetivo e política versionados | P1 | Não avaliado |  |  |  |  |

## M. Arquitetura assíncrona, filas e jobs

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M-01 | Contexto de autorização no job | P0 | Não avaliado |  |  |  |  |
| M-02 | Worker sem privilégio total | P0 | Não avaliado |  |  |  |  |
| M-03 | Quem pode publicar | P0 | Não avaliado |  |  |  |  |
| M-04 | Mensagem como entrada não confiável | P1 | Não avaliado |  |  |  |  |
| M-05 | Idempotência | P0 | Não avaliado |  |  |  |  |
| M-06 | Retry e fila de mortas | P1 | Não avaliado |  |  |  |  |
| M-07 | Dados na fila e na fila de mortas | P1 | Não avaliado |  |  |  |  |
| M-08 | Outbox | P1 | Não avaliado |  |  |  |  |
| M-09 | Replay e ordem | P1 | Não avaliado |  |  |  |  |
| M-10 | Agendador | P1 | Não avaliado |  |  |  |  |
| M-11 | Limites por tenant | P2 | Não avaliado |  |  |  |  |
| M-12 | Painel da fila | P0 | Não avaliado |  |  |  |  |

## N. Comunicação entre serviços e módulos

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| N-01 | Autenticação entre serviços | P0 | Não avaliado |  |  |  |  |
| N-02 | Autorização entre serviços | P0 | Não avaliado |  |  |  |  |
| N-03 | Uma credencial por serviço | P1 | Não avaliado |  |  |  |  |
| N-04 | Banco por serviço ou schema por módulo | P1 | Não avaliado |  |  |  |  |
| N-05 | Rede interna | P0 | Não avaliado |  |  |  |  |
| N-06 | Gateway | P1 | Não avaliado |  |  |  |  |
| N-07 | Timeout e disjuntor | P1 | Não avaliado |  |  |  |  |
| N-08 | Rastreamento | P1 | Não avaliado |  |  |  |  |
| N-09 | Fronteira de módulo | P2 | Não avaliado |  |  |  |  |

## O. Cache, pool de conexões e tratamento de dados

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| O-01 | Chave de cache por tenant | P0 | Não avaliado |  |  |  |  |
| O-02 | Cache na borda | P0 | Não avaliado |  |  |  |  |
| O-03 | Autorização em cache | P1 | Não avaliado |  |  |  |  |
| O-04 | Dado sensível em cache | P1 | Não avaliado |  |  |  |  |
| O-05 | Importação de arquivo | P1 | Não avaliado |  |  |  |  |
| O-06 | Exportação | P0 | Não avaliado |  |  |  |  |
| O-07 | Paginação e limite | P1 | Não avaliado |  |  |  |  |
| O-08 | Integração em lote | P2 | Não avaliado |  |  |  |  |
| O-09 | Dados de produção fora de produção | P1 | Não avaliado |  |  |  |  |
| O-10 | Cache só do tipo esperado | P1 | Não avaliado |  |  |  |  |
| O-11 | Custo de consulta cara | P1 | Não avaliado |  |  |  |  |

## P. LGPD e direitos do titular

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | Papéis definidos | P1 | Não avaliado |  |  |  |  |
| P-02 | Base legal e finalidade | P1 | Não avaliado |  |  |  |  |
| P-03 | Registro das operações de tratamento | P1 | Não avaliado |  |  |  |  |
| P-04 | Direitos do titular | P1 | Não avaliado |  |  |  |  |
| P-05 | Encarregado | P2 | Não avaliado |  |  |  |  |
| P-06 | Relatório de impacto | P2 | Não avaliado |  |  |  |  |
| P-07 | Operadores e suboperadores | P1 | Não avaliado |  |  |  |  |
| P-08 | Transferência internacional | P1 | Não avaliado |  |  |  |  |
| P-09 | Comunicação de incidente | P0 | Não avaliado |  |  |  |  |
| P-10 | Registro de incidentes | P1 | Não avaliado |  |  |  |  |
| P-11 | Dado pessoal em IA | P1 | Não avaliado |  |  |  |  |

## Q. Acesso administrativo, suporte e operação privilegiada

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Q-01 | Painel administrativo | P0 | Não avaliado |  |  |  |  |
| Q-02 | Acesso de suporte a dados de cliente | P0 | Não avaliado |  |  |  |  |
| Q-03 | Operação direta no banco de produção | P1 | Não avaliado |  |  |  |  |
| Q-04 | Acesso de emergência | P1 | Não avaliado |  |  |  |  |
| Q-05 | Saída de pessoa do time | P1 | Não avaliado |  |  |  |  |
| Q-06 | Contas de serviço | P2 | Não avaliado |  |  |  |  |
| Q-07 | Mudança de permissão | P1 | Não avaliado |  |  |  |  |

## R. Testes ofensivos internos

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | Autorização e escopo do teste | P0 | Não avaliado |  |  |  |  |
| R-02 | Superfície exposta | P0 | Não avaliado |  |  |  |  |
| R-03 | Autorização por objeto e por função | P0 | Não avaliado |  |  |  |  |
| R-04 | Sessão | P1 | Não avaliado |  |  |  |  |
| R-05 | TLS/PQC por trecho | P2 (P1 conforme vida útil do sigilo ou requisito) | Não avaliado |  |  |  |  |
| R-06 | Assinatura e downgrade PQC | P2 (P1 para sistemas de alta criticidade) | Não avaliado |  |  |  |  |
| R-07 | Fluxos funcionais e de API | P1 | Não avaliado |  |  |  |  |
| R-08 | DAST no pipeline | P2 | Não avaliado |  |  |  |  |
| R-09 | Dado nos testes | P1 | Não avaliado |  |  |  |  |
| R-10 | Achado vira caso | P1 | Não avaliado |  |  |  |  |
| R-11 | Força bruta, enumeração e código de uso único | P0 | Não avaliado |  |  |  |  |
| R-12 | Fixação, sequestro e fim de sessão | P1 | Não avaliado |  |  |  |  |
| R-13 | MFA, passkeys e caminhos alternativos | P1 | Não avaliado |  |  |  |  |
| R-14 | JWT: forja e confusão | P0 | Não avaliado |  |  |  |  |
| R-15 | OAuth e OIDC: fluxo de login | P0 | Não avaliado |  |  |  |  |
| R-16 | CORS e limite de taxa | P0 | Não avaliado |  |  |  |  |
| R-17 | Injeções além de SQL | P0 | Não avaliado |  |  |  |  |
| R-18 | Arquivos e tempo real | P1 | Não avaliado |  |  |  |  |
| R-19 | Cache, métodos e integrações de entrada | P1 | Não avaliado |  |  |  |  |
| R-20 | Banco: políticas, funções e armazenamento | P0 | Não avaliado |  |  |  |  |
| R-21 | Criptografia: hash, cifra e TLS | P0 | Não avaliado |  |  |  |  |
| R-22 | Detecção: cada teste nomeia seu alerta | P1 | Não avaliado |  |  |  |  |
| R-23 | Rede e protocolos | P0 | Não avaliado |  |  |  |  |
| R-24 | Pessoas e contas | P1 | Não avaliado |  |  |  |  |

## S. Integridade de regras e fluxos de negócio

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Inventário de fluxos críticos | P1 | Não avaliado |  |  |  |  |
| S-02 | Regras e invariantes documentados | P0 quando afeta dinheiro, privilégio, dados ou estado irreversível; P1 nos demais | Não avaliado |  |  |  |  |
| S-03 | Máquina de estados no servidor | P0 | Não avaliado |  |  |  |  |
| S-04 | Valores autoritativos no servidor | P0 | Não avaliado |  |  |  |  |
| S-05 | Autorização contextual por transição | P0 | Não avaliado |  |  |  |  |
| S-06 | Sequência, salto e reordenação | P0 | Não avaliado |  |  |  |  |
| S-07 | Repetição, replay e idempotência | P0 para efeito financeiro ou irreversível; P1 nos demais | Não avaliado |  |  |  |  |
| S-08 | Concorrência e race conditions | P0 quando afeta dinheiro, estoque, privilégio ou integridade; P1 nos demais | Não avaliado |  |  |  |  |
| S-09 | Limites e abuso do fluxo | P1 | Não avaliado |  |  |  |  |
| S-10 | Atomicidade e rollback | P0 | Não avaliado |  |  |  |  |
| S-11 | Falha fechada e recuperação | P0 | Não avaliado |  |  |  |  |
| S-12 | Auditoria de mudanças de estado | P1 | Não avaliado |  |  |  |  |
| S-13 | Testes de invariantes e regressão | P0 para invariantes P0; P1 nos demais | Não avaliado |  |  |  |  |
| S-14 | Aprovação por mais de uma pessoa | P1 | Não avaliado |  |  |  |  |
| S-15 | Tempo humano realista | P2 | Não avaliado |  |  |  |  |

## U. Tokens, OAuth e identidade federada

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U-01 | Quando usar JWT | P1 | Não avaliado |  |  |  |  |
| U-02 | Assinatura antes do conteúdo | P0 | Não avaliado |  |  |  |  |
| U-03 | Lista fechada de algoritmos | P0 | Não avaliado |  |  |  |  |
| U-04 | Chave só de fonte pré-configurada | P0 | Não avaliado |  |  |  |  |
| U-05 | Validade do token | P1 | Não avaliado |  |  |  |  |
| U-06 | Tipo, finalidade, emissor e audiência | P0 | Não avaliado |  |  |  |  |
| U-07 | Conteúdo do token | P1 | Não avaliado |  |  |  |  |
| U-08 | Rotação de chave e revogação | P1 | Não avaliado |  |  |  |  |
| U-09 | Transporte e guarda do token | P0 | Não avaliado |  |  |  |  |
| U-10 | Refresh token | P0 | Não avaliado |  |  |  |  |
| U-11 | Fluxo permitido | P0 | Não avaliado |  |  |  |  |
| U-12 | Validação do ID Token | P0 | Não avaliado |  |  |  |  |
| U-13 | Vários provedores e vínculo de conta | P1 | Não avaliado |  |  |  |  |
| U-14 | Escopos e tokens do provedor | P1 | Não avaliado |  |  |  |  |
| U-15 | URL de retorno | P1 | Não avaliado |  |  |  |  |
| U-16 | Força, recência e logout federado | P1 | Não avaliado |  |  |  |  |
| U-17 | Token destinado à API | P0 | Não avaliado |  |  |  |  |
| U-18 | Token preso ao remetente | P2 (P1 em L3) | Não avaliado |  |  |  |  |
| U-19 | Credencial de máquina | P1 | Não avaliado |  |  |  |  |
| U-20 | Código, redirecionamento e grants | P0 quando a plataforma é o provedor; P1 como conferência | Não avaliado |  |  |  |  |
| U-21 | Refresh, clientes, escopos e consentimento | P0 quando a plataforma é o provedor; P1 como conferência | Não avaliado |  |  |  |  |

## V. Redes e protocolos

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V-01 | Inventário de portas e serviços | P0 | Não avaliado |  |  |  |  |
| V-02 | Protocolo sem cifra proibido | P0 | Não avaliado |  |  |  |  |
| V-03 | SSH | P0 | Não avaliado |  |  |  |  |
| V-04 | Banco, cache, fila e painel sem porta pública | P0 | Não avaliado |  |  |  |  |
| V-05 | DNS: zona, registros órfãos e autoridade | P1 | Não avaliado |  |  |  |  |
| V-06 | E-mail do domínio | P1 | Não avaliado |  |  |  |  |
| V-07 | Origem escondida atrás da borda | P1 | Não avaliado |  |  |  |  |
| V-08 | Firewall como código | P1 | Não avaliado |  |  |  |  |
| V-09 | Saída controlada | P2 | Não avaliado |  |  |  |  |
| V-10 | Relógio sincronizado | P2 | Não avaliado |  |  |  |  |
| V-11 | Rede interna segmentada | P1 | Não avaliado |  |  |  |  |
| V-12 | Protocolos de rede corporativa | P1 | Não avaliado |  |  |  |  |
| V-13 | Captura de tráfego em laboratório | P2 | Não avaliado |  |  |  |  |
| V-14 | Serviço de terceiro na rede | P2 | Não avaliado |  |  |  |  |

## W. Pessoas, contas e continuidade

| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W-01 | Recuperação de conta pelo suporte | P0 | Não avaliado |  |  |  |  |
| W-02 | Phishing de administrador | P0 | Não avaliado |  |  |  |  |
| W-03 | Máquina de quem desenvolve | P1 | Não avaliado |  |  |  |  |
| W-04 | Repositório protegido | P1 | Não avaliado |  |  |  |  |
| W-05 | Ponto único de falha | P0 | Não avaliado |  |  |  |  |
| W-06 | Fornecedor que falha | P1 | Não avaliado |  |  |  |  |
| W-07 | Pagamento sem dado de cartão | P0 | Não avaliado |  |  |  |  |
| W-08 | Canal para reportar falha | P1 | Não avaliado |  |  |  |  |
| W-09 | Saída de cliente | P1 | Não avaliado |  |  |  |  |
| W-10 | Consentimento de cookies e rastreadores | P1 | Não avaliado |  |  |  |  |
| W-11 | Dependência sugerida por IA | P1 | Não avaliado |  |  |  |  |
| W-12 | Guarda de registros de acesso | P1 | Não avaliado |  |  |  |  |
| W-13 | Comunicação de incidente a pessoas | P1 | Não avaliado |  |  |  |  |

## T. Plano de evolução da revisão (se ativada)

| ID | Frente | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | Escopo e ambiente de teste | P0 | Não avaliado |  |  |  |  |
| T-02 | Inventário da arquitetura | P1 | Não avaliado |  |  |  |  |
| T-03 | Server Actions e handlers | P0 | Não avaliado |  |  |  |  |
| T-04 | Armazenamento de senhas | P0 | Não avaliado |  |  |  |  |
| T-05 | SQL Injection | P0 | Não avaliado |  |  |  |  |
| T-06 | Exposição em respostas | P1 | Não avaliado |  |  |  |  |
| T-07 | Cookies e sessão | P1 | Não avaliado |  |  |  |  |
| T-08 | Rate limit, lockout e enumeração | P1 | Não avaliado |  |  |  |  |
| T-09 | Headers e CSP | P1 | Não avaliado |  |  |  |  |
| T-10 | Autorização e isolamento | P0 | Não avaliado |  |  |  |  |
| T-11 | XSS, CSRF e entradas | P0/P1 | Não avaliado |  |  |  |  |
| T-12 | Lógica de negócio | P0 | Não avaliado |  |  |  |  |
| T-13 | Inventário criptográfico | P1 | Não avaliado |  |  |  |  |
| T-14 | Migração pós-quântica | P2 (P1 com sigilo de longa duração) | Não avaliado |  |  |  |  |
| T-15 | Agilidade criptográfica e chaves | P1 | Não avaliado |  |  |  |  |
| T-16 | Logs e erros | P1 | Não avaliado |  |  |  |  |
| T-17 | Regressão | P1 | Não avaliado |  |  |  |  |
| T-18 | Tokens e login federado | P0 | Não avaliado |  |  |  |  |
| T-19 | Redes e protocolos | P0 | Não avaliado |  |  |  |  |
| T-20 | Pessoas, contas e continuidade | P0 | Não avaliado |  |  |  |  |
| T-21 | Detecção e alerta | P1 | Não avaliado |  |  |  |  |

## L. Resultado da avaliação

Preenchido a cada revisão em `docs/seguranca/revisoes/AAAA-MM-DD-<gate>.md`, no formato de
`modelos/revisao.md`. P0 não conforme bloqueia o release.
