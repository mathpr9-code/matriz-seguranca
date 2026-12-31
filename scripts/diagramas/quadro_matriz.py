"""Gera diagramas/quadro-matriz.excalidraw.json (fonte) e a prévia SVG.

Quadro de aplicação da Matriz de Segurança: o ciclo da revisão em cima, uma coluna por
camada da plataforma (o caminho de uma requisição) e as faixas transversais embaixo.
Versão de 31/12/2026.

    python scripts/diagramas/quadro_matriz.py
    rsvg-convert -z 2 /tmp/quadro-matriz.svg -o diagramas/quadro-matriz.png
"""
from __future__ import annotations

from pathlib import Path

from quadro import Board, wrap, LINE_H

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "diagramas"

X0, CW, GAP = 40, 236, 16
N = 8
FULL = N * CW + (N - 1) * GAP
COLX = [X0 + i * (CW + GAP) for i in range(N)]
INK, MUTED = "#0f172a", "#475569"
RED = "#b91c1c"

CICLO = [
    ("1 · Desenhar", "Etapa 0: canvas, fronteiras de confiança, modelo de ameaças, classificação de dados"),
    ("2 · Ativar seções", "A a J, V e W sempre; K, M, N, O, P, Q, R, S e U conforme a arquitetura; T na primeira revisão ou reavaliação"),
    ("3 · Construir com os P0", "Cada fase traz os controles dela; nada fica para uma auditoria no fim"),
    ("4 · Provar", "Testes ofensivos em staging; evidência sanitizada por controle"),
    ("5 · Revisão assinada", "Sessão separada da construção, no modelo da seção L; P0 não conforme bloqueia o release"),
    ("6 · Operar e reavaliar", "Catálogo de eventos e alerta por classe de ataque (ataque sem alerta reprova); pessoas e contas; reavaliação a cada mudança de permissão ou dado"),
]

# nome, cor, seções, ataques, controles, evidência
COLUNAS = [
    ("Navegador", "#2563eb", "G",
     ["XSS", "CSRF", "Clickjacking e tabnabbing", "Upload que vira página"],
     ["Saída codificada por contexto e CSP com nonce", "SameSite + token ou Origin em ação mutável",
      "Cookie __Host-, Secure, HttpOnly", "Upload: conteúdo real conferido, servido de outra origem",
      "SRI em script de terceiro"],
     "Burp/ZAP: payload em todo campo volta codificado · Semgrep nos sinks de DOM · ação mutável de outra origem → 403 · headers com valor (HSTS 1 ano, object-src none) · SVG com script → inerte"),
    ("Borda e rede", "#0891b2", "I · G · R · V",
     ["Força bruta e bots", "Downgrade de TLS", "Resposta privada em cache", "Porta, painel ou origem expostos", "Subdomínio órfão, e-mail forjado"],
     ["HTTPS e HSTS", "WAF e limite de taxa nas rotas caras", "Rota autenticada fora do cache público",
      "TLS e acordo de chaves registrados por trecho", "Só as portas do inventário; banco e painel sem porta pública; origem só pela borda", "SPF -all, DKIM, DMARC reject; AXFR fechado; CAA"],
     "Gobuster: .env, .git, backup, admin → 404 · ZAP baseline: headers · Intruder: 429 no limite · openssl 3.5 por trecho · Nmap -p- -sV de fora = inventário · dig AXFR → recusado · curl ao IP de origem → nada"),
    ("Identidade", "#4f46e5", "C · U · Q",
     ["Credential stuffing", "Sequestro de sessão", "Enumeração de contas", "JWT forjado, OAuth sem PKCE"],
     ["Política de senha e senha vazada barrada", "MFA em perfil privilegiado, passkey para admin",
      "Tempo ocioso e absoluto; logout mata no servidor", "Limite por conta e por IP; código de uso único preso ao pedido",
      "JWT: assinatura, alg, iss, aud, exp; login externo só code + PKCE"],
     "Schema/provedor: Argon2id com salt · Burp: token muda no login, morre no logout e na troca de senha · Intruder: mesma resposta e tempo p/ conta que existe ou não · código reusado ou vencido → recusado · jwt_tool: alg none, chave confundida, aud alheio → 401"),
    ("API e Server Actions", "#7c3aed", "F · D",
     ["IDOR / BOLA", "BFLA e mass assignment", "SSRF, SSTI, XXE, prototype pollution", "CORS aberto e rate limit por IP só"],
     ["Toda Action é endpoint: sessão, tenant e schema no servidor", "Allowlist de campos e de origens (CORS exato)",
      "Limite por conta além de IP; 429 vira alerta", "Negar por padrão; falha fechada", "WebSocket: Origin e canal autorizados"],
     "Burp + Autorize: toda requisição do tenant A refeita com o token do B → 403 · role/tenant_id no JSON ignorado · Origin alheia sem ACAO · Intruder trocando IP → 429 por conta · payload de cada injeção inerte"),
    ("Regra de negócio", "#b45309", "S",
     ["Pular ou reordenar etapa", "Preço ou status vindo do cliente", "Replay de requisição ou webhook",
      "Race condition"],
     ["Máquina de estados no servidor", "Valor calculado no servidor", "Idempotência", "Transação e rollback", "Segunda pessoa aprova o alto valor"],
     "Repeater: etapa fora de ordem → recusada · 20 requisições em paralelo (single-packet) → um efeito · webhook 2x → um efeito · tudo conferido no banco"),
    ("Dados", "#d97706", "E · H · P",
     ["SQL Injection", "Vazamento entre tenants", "Função definer ou view que ignora a RLS", "Política anônima por status"],
     ["Consulta parametrizada", "RLS habilitada e forçada, testada por tabela no pipeline", "Definer com search_path fixo; view security_invoker",
      "Papel da app sem BYPASSRLS; TLS verify-full; pg_hba só hostssl", "Argon2id nos mínimos da OWASP; AES-GCM com chave no KMS; dump não revela campo sensível"],
     "sqlmap em staging + Semgrep: zero concatenação · pgTAP: RLS por operação com 2 tenants · catálogo sem tabela sem RLS · IDs sem sessão → nada · canal de outro tenant → nenhum evento · CBOM preenchido"),
    ("Assíncrono e serviços", "#059669", "M · N · O",
     ["Job sem contexto de tenant", "Mensagem forjada ou duplicada", "Serviço interno exposto",
      "Cache misturando tenants"],
     ["Worker reaplica a autorização", "Idempotência e fila de mortas", "Autenticação entre serviços",
      "Chave de cache por tenant"],
     "Mesma mensagem 2x → um efeito · sem tenant → fila de mortas e alerta · serviço interno sem token → 401 · processo derrubado no outbox → nada se perde"),
    ("IA e agentes", "#dc2626", "K",
     ["Prompt injection", "Agência excessiva", "Vazamento de contexto oculto", "Consumo sem limite"],
     ["Backend autoriza cada ferramenta", "Ação com efeito só com confirmação", "Verificador de saída em código",
      "Tetos de turno, entrada e custo"],
     "promptfoo/garak: injeção direta e via documento · canário do prompt nunca sai · ferramenta fora da política → backend recusa · loop → teto dispara"),
]

FAIXAS = [
    ("Sempre", INK,
     "A modelo de ameaças e decisões em ADR · B segredos no cofre, nada no frontend nem no Git, teto de gasto por chave · "
     "B.1 agente de código não lê .env · I cadeia de suprimentos com versões fixas e SBOM · J catálogo de eventos, alerta por classe de ataque, iscas, log em sistema separado e restore testado · W passkey em toda conta administrativa, segunda via de cada conta crítica, security.txt, saída de cliente eliminada"),
    ("Criptografia e pós-quântica", "#9f1239",
     "128 bits no mínimo · cifra autenticada, só hash aprovado, CSPRNG com 128 bits · TLS 1.3 por trecho e cliente que valida certificado · inventário criptográfico: algoritmo, finalidade, biblioteca, fornecedor e vida útil do sigilo · "
     "migração por ondas: ML-KEM no acordo de chaves, ML-DSA e SLH-DSA nas assinaturas · agilidade criptográfica e teste de downgrade · "
     "cada trecho testado à parte: navegador → borda, borda → origin, serviço → serviço"),
    ("Pessoas e continuidade (W)", "#6d28d9",
     "Passkey ou chave física em toda conta administrativa · recuperação de conta só com prova de identidade · segunda via de cada conta crítica, testada por ano · "
     "máquina de quem desenvolve cifrada e sem segredo de produção · fornecedor que falha: exportação testada · security.txt · saída de cliente com eliminação conferida · "
     "dado de cartão nunca no servidor · cookies só com consentimento, recusa tão fácil quanto o aceite"),
    ("Testes ofensivos (R)", "#991b1b",
     "Só no que é seu, com escopo escrito, em staging e com dado fictício · Gobuster: superfície · Burp Suite (Repeater, Intruder, Autorize) e ZAP: sessão, autorização, injeção, corrida · "
     "sqlmap: SQLi · TestSprite: fluxos, papéis e regras de negócio · promptfoo e garak: IA · cada teste nomeia o alerta de J que deve disparar: ataque sem alerta reprova · todo achado vira teste na suíte de erros"),
    ("Pipeline", "#334155",
     "A cada push: gitleaks (segredos, inclusive no histórico) · Semgrep (SAST) · auditoria de dependências e Trivy · SBOM com Syft · "
     "a cada release: ZAP baseline em staging e a suíte de erros inteira · nada publica com a suíte vermelha"),
    ("Na plataforma", "#047857",
     "docs/seguranca/ no repositório privado: matriz.md, modelo-de-ameacas.md, inventário de segredos, agentes de desenvolvimento, "
     "evidencias/ e revisoes/ · copiados de modelos/ num commit fixo · cada controle com ID estável (A-02, D-03, S-04, T-01) · "
     "cada teste com ID SEC-<controle>-<nnn> · nada da plataforma real entra neste repositório público"),
    ("Revisão inicial (T)", "#7c2d12",
     "T-01 a T-21: escopo, inventário pelo código, Server Actions, senhas, SQLi, exposição em respostas, cookies, rate limit, headers, "
     "autorização, XSS e CSRF, lógica de negócio, criptografia e pós-quântica, logs, regressão · o visto no DevTools é hipótese a provar, não conformidade"),
    ("Prioridade", "#c2410c",
     "P0 bloqueia a publicação · P1 corrigido antes do release ou mitigação aceita por escrito · P2 plano com responsável e prazo · P3 melhoria contextual"),
    ("Evidência", "#334155",
     "Configuração, teste, captura sanitizada, log ou revisão de código · \"está implementado\" sem teste não conta · "
     "cabeçalho presente, mensagem na tela ou TLS 1.3 não provam nada sozinhos · nunca token, senha ou cookie na matriz"),
    ("Gate", INK,
     "Revisão em sessão separada da construção, com nome, data e versão · cada P0 conferido com evidência · P1 pendentes com prazo · "
     "riscos aceitos registrados com quem aprovou (seção L)"),
    ("Cobertura", "#1e40af",
     "ASVS 5.0 com L1 e L2 completos e L3 por risco · WSTG · OWASP Top 10:2025 · API Security Top 10:2023 · LLM Top 10 2026 · Agentic Top 10 2026 · MCP Top 10 · "
     "NIST FIPS 203, 204 e 205 · LGPD e Resolução CD/ANPD nº 15/2024"),
]

b = Board(seed=1203)


def chip(x, y, label, color):
    w = len(label) * 11 * 0.62 + 16
    b.rect(x, y, w, 20, color, color, radius=10)
    b.text(x + w / 2, y + 4, label, 11, "#ffffff", "center", bold=True)


# ---------- título ----------
b.text(X0, 16, "Matriz de Segurança — como aplico em cada plataforma", 28, INK, bold=True)
b.text(X0, 57, "A arquitetura escolhida ativa as seções. 381 controles em 24 seções, cada um com critério, evidência e prioridade, conferidos contra o ASVS 5.0. "
       "Nada vai para produção sem a revisão assinada. Versão de 31/12/2026", 15, MUTED)

# ---------- ciclo ----------
cy = 96
cn = len(CICLO)
cgap = 26
cw = (FULL - (cn - 1) * cgap) / cn
for i, (nome, txt) in enumerate(CICLO):
    x = X0 + i * (cw + cgap)
    b.rect(x, cy, cw, 92, INK, "#f8fafc", sw=2, radius=10)
    b.text(x + 14, cy + 10, nome, 15, INK, bold=True)
    b.text(x + 14, cy + 36, txt, 12, "#334155", max_w=cw - 28)
    if i < cn - 1:
        b.arrow([(x + cw + 2, cy + 46), (x + cw + cgap - 2, cy + 46)], "#334155", sw=2)

# ---------- colunas ----------
HY = cy + 92 + 34
b.text(X0, HY - 26, "O CAMINHO DE UMA REQUISIÇÃO — cada camada, o que ataca, o que a matriz exige e como prova", 13, MUTED, bold=True)
tops = []
for i, (nome, cor, secs, atks, ctrls, ev) in enumerate(COLUNAS):
    x = COLX[i]
    b.rect(x, HY, CW, 44, cor, cor, radius=10)
    b.text(x + CW / 2, HY + 12, nome, 16.5, "#ffffff", "center", bold=True)
    y = HY + 56
    b.text(x + 12, y, "SEÇÕES", 11, cor, bold=True)
    chip(x + 70, y - 3, secs, cor)
    tops.append(y + 30)

y_atk = max(tops)
atk_h = max(sum(len(wrap('· ' + a, CW - 44, 12).split('\n')) * 12 * LINE_H + 10 for a in col[3]) for col in COLUNAS) + 34
ends = []
for i, (nome, cor, secs, atks, ctrls, ev) in enumerate(COLUNAS):
    x = COLX[i]
    y = y_atk
    b.rect(x + 10, y, CW - 20, atk_h, RED, "#fef2f2", sw=1.2, radius=8)
    b.text(x + 22, y + 10, "O QUE ATACA", 11, "#991b1b", bold=True)
    yy = y + 30
    for a in atks:
        yy += b.text(x + 22, yy, "· " + a, 12, "#7f1d1d", max_w=CW - 44) + 10
    ends.append(y + atk_h + 12)

y_ctl = max(ends)
ctl_h = max(sum(len(wrap('· ' + c, CW - 44, 12).split("\n")) * 12 * LINE_H + 14 for c in col[4]) for col in COLUNAS) + 40
ev_y = y_ctl + ctl_h + 12
ev_h = max(len(wrap(col[5], CW - 44, 11.5).split("\n")) for col in COLUNAS) * 11.5 * LINE_H + 40
col_bottom = ev_y + ev_h + 12
for i, (nome, cor, secs, atks, ctrls, ev) in enumerate(COLUNAS):
    x = COLX[i]
    b.rect(x + 10, y_ctl, CW - 20, ctl_h, "#047857", "#ecfdf5", sw=1.2, radius=8)
    b.text(x + 22, y_ctl + 10, "O QUE A MATRIZ EXIGE", 11, "#065f46", bold=True)
    yy = y_ctl + 30
    for c in ctrls:
        yy += b.text(x + 22, yy, "· " + c, 12, "#064e3b", max_w=CW - 44) + 14
    b.rect(x + 10, ev_y, CW - 20, ev_h, "#64748b", "#f8fafc", sw=1.2, dashed=True, radius=8)
    b.text(x + 22, ev_y + 10, "COMO PROVO", 11, "#334155", bold=True)
    b.text(x + 22, ev_y + 28, ev, 11.5, "#334155", max_w=CW - 44)
    b.rect(x, HY, CW, col_bottom - HY, cor, "transparent", sw=2, radius=12)
for i in range(N - 1):
    b.arrow([(COLX[i] + CW, HY + 22), (COLX[i + 1], HY + 22)], "#334155", sw=2)

# ---------- faixas ----------
y = col_bottom + 26
for nome, cor, txt in FAIXAS:
    t = wrap(txt, FULL - 280, 13)
    h = max(50, len(t.split("\n")) * 13 * LINE_H + 28)
    b.rect(X0, y, FULL, h, cor, "#ffffff", sw=2, radius=10)
    b.text(X0 + 18, y + h / 2 - 10, nome, 15.5, cor, bold=True)
    b.text(X0 + 260, y + (h - len(t.split("\n")) * 13 * LINE_H) / 2, t, 13, "#334155")
    y += h + 12

b.text(X0, y + 4, "Matriz completa: github.com/mathpr9-code/matriz-seguranca (matriz-de-seguranca.md) · "
       "construção da plataforma: github.com/mathpr9-code/framework-plataformas", 12, "#64748b")

b.save(str(OUT / "quadro-matriz.excalidraw.json"), "/tmp/quadro-matriz.svg")
print("ok")
