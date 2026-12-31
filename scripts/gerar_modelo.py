"""Gera modelos/matriz-da-plataforma.md a partir de matriz-de-seguranca.md.

O modelo é a matriz que cada plataforma copia para docs/seguranca/matriz.md e preenche.
Cada controle ganha um ID estável (seção + número: A-01, B1-03, S-07), usado nas
evidências, nas revisões e nos casos da suíte de erros (SEC-<ID>).

Rodar sempre que matriz-de-seguranca.md mudar:
    python scripts/gerar_modelo.py
O teste `python scripts/gerar_modelo.py --conferir` falha se o modelo estiver desatualizado.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MATRIZ = RAIZ / "matriz-de-seguranca.md"
MODELO = RAIZ / "modelos" / "matriz-da-plataforma.md"

SEMPRE = {"A", "B", "B.1", "C", "D", "E", "F", "G", "H", "I", "J", "V", "W"}
QUANDO = {
    "K": "a plataforma tem IA",
    "M": "há fila, jobs ou agendador",
    "N": "há mais de um serviço, ou módulo com dado sensível",
    "O": "há pool de conexões, cache, importação ou exportação",
    "P": "há dado pessoal",
    "Q": "há painel administrativo ou acesso de suporte",
    "R": "há deploy público, ou mudança de autenticação, API, domínio ou storage",
    "S": "há fluxo de negócio que muda estado, dinheiro, estoque, reserva, permissão ou aprovação",
    "U": "há JWT, login com provedor externo (OAuth/OIDC), API consumida por terceiro com token, ou a plataforma é provedor de identidade",
}

TITULO = re.compile(r"^## ([A-Z](?:\.1)?)\. (.+)$")


def secoes(texto: str) -> list[tuple[str, str, list[tuple[str, str]]]]:
    """Devolve (letra, título, [(controle, prioridade)]) de cada seção com tabela de controles."""
    saida: list[tuple[str, str, list[tuple[str, str]]]] = []
    atual = None
    em_tabela = False
    for linha in texto.splitlines():
        m = TITULO.match(linha)
        if m:
            atual = (m.group(1), m.group(2).strip(), [])
            saida.append(atual)
            em_tabela = False
            continue
        if atual is None:
            continue
        if linha.startswith("| Controle |"):
            em_tabela = True
            continue
        if em_tabela:
            if not linha.startswith("|"):
                em_tabela = False
                continue
            if linha.startswith("| ---"):
                continue
            celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
            if len(celulas) >= 3:
                atual[2].append((celulas[0], celulas[-1]))
    return [s for s in saida if s[2]]


def frentes_t(texto: str) -> list[tuple[str, str, str]]:
    """Frentes da seção T (tabela | ID | Frente | Prioridade | O que fecha |)."""
    saida = []
    for linha in texto.splitlines():
        m = re.match(r"^\| (T-\d{2}) \| ([^|]+) \| ([^|]+) \|", linha)
        if m:
            saida.append((m.group(1), m.group(2).strip(), m.group(3).strip()))
    return saida


def ident(letra: str, n: int) -> str:
    return f"{letra.replace('.', '')}-{n:02d}"


def gerar(texto: str) -> str:
    partes = [
        "# Matriz de Segurança — <nome da plataforma>",
        "",
        "> Gerado por `scripts/gerar_modelo.py` a partir de `matriz-de-seguranca.md` do repositório",
        "> [matriz-seguranca](https://github.com/mathpr9-code/matriz-seguranca). Copie para",
        "> `docs/seguranca/matriz.md` da plataforma. O como verificar de cada controle está na matriz",
        "> completa; aqui ficam só o status e a prova. Nunca registrar valor de token, cookie, senha,",
        "> chave ou dado pessoal real.",
        "",
        "| Campo | Valor |",
        "| --- | --- |",
        "| Plataforma | <nome> |",
        "| Versão da matriz | <commit do matriz-seguranca usado> |",
        "| Ambiente avaliado | <staging / produção> |",
        "| Build ou commit avaliado | <hash> |",
        "| Revisor de segurança | <nome>, em sessão separada da construção |",
        "| Última revisão | <AAAA-MM-DD> (`docs/seguranca/revisoes/`) |",
        "",
        "Status: Não avaliado · Em andamento · Conforme · Não conforme · Não aplicável.",
        "Prioridade: P0 bloqueia a publicação; P1 corrigido antes do release ou mitigado por escrito;",
        "P2 e P3 no plano de melhoria. A coluna Evidência aponta o arquivo em",
        "`docs/seguranca/evidencias/` (formato em `modelos/evidencia.md`).",
        "",
        "## Seções ativadas",
        "",
        "A a J valem sempre. As outras entram pela arquitetura (canvas e ADR). Seção que não se aplica",
        "fica marcada com o motivo.",
        "",
        "| Seção | Ativada | Por quê (peça do canvas ou ADR) |",
        "| --- | --- | --- |",
    ]
    lista = secoes(texto)
    for letra, titulo, _ in lista:
        if letra in SEMPRE:
            partes.append(f"| {letra} · {titulo} | Sim | Vale para toda plataforma |")
        else:
            partes.append(f"| {letra} · {titulo} | <sim / não> | Obrigatória quando {QUANDO.get(letra, '<motivo>')} |")
    partes += [
        "| T · Plano de evolução da revisão | <sim / não> | Primeira revisão ou reavaliação com pendências |",
        "",
    ]
    for letra, titulo, controles in lista:
        partes += [
            f"## {letra}. {titulo}",
            "",
            "| ID | Controle | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for i, (controle, prioridade) in enumerate(controles, 1):
            partes.append(f"| {ident(letra, i)} | {controle} | {prioridade} | Não avaliado |  |  |  |  |")
        partes.append("")
    frentes = frentes_t(texto)
    if frentes:
        partes += [
            "## T. Plano de evolução da revisão (se ativada)",
            "",
            "| ID | Frente | Prioridade | Status | Responsável | Evidência | Data | Ação corretiva |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for fid, frente, prioridade in frentes:
            partes.append(f"| {fid} | {frente} | {prioridade} | Não avaliado |  |  |  |  |")
        partes.append("")
    partes += [
        "## L. Resultado da avaliação",
        "",
        "Preenchido a cada revisão em `docs/seguranca/revisoes/AAAA-MM-DD-<gate>.md`, no formato de",
        "`modelos/revisao.md`. P0 não conforme bloqueia o release.",
        "",
    ]
    return "\n".join(partes)


def main() -> int:
    novo = gerar(MATRIZ.read_text(encoding="utf-8"))
    if "--conferir" in sys.argv:
        atual = MODELO.read_text(encoding="utf-8") if MODELO.exists() else ""
        if atual != novo:
            print("modelos/matriz-da-plataforma.md desatualizado: rode python scripts/gerar_modelo.py")
            return 1
        print("modelo em dia")
        return 0
    MODELO.parent.mkdir(exist_ok=True)
    MODELO.write_text(novo, encoding="utf-8")
    total = sum(len(c) for _, _, c in secoes(MATRIZ.read_text(encoding="utf-8")))
    print(f"modelo gerado: {total} controles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
