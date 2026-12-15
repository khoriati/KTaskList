#!/usr/bin/env python3
"""Gera os gráficos SVG da documentação em docs/assets/ (pt-BR e en-US).

Uso: python3 scripts/gerar-graficos-docs.py

Os SVGs são versionados; rode este script só quando mudar textos ou números
(por exemplo, a contagem de testes) e confira o resultado no navegador.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

DESTINO = Path(__file__).resolve().parent.parent / "docs" / "assets"
FONTE = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# ---------------------------------------------------------------- textos

TEXTOS = {
    "pt": {
        "tagline": ["Suas tarefas em um mapa mental,", "direto na barra de menu do Mac."],
        "sub": "Nativo para macOS 14+  ·  Markdown  ·  Lembretes  ·  Anexos",
        "pills": ["Gratuito", "Código aberto (MIT)", "100% local"],
        "mapa": ["Projeto X", "Requisitos", "Entrevistas", "Protótipo", "Casa", "Pagar contas", "Mercado"],
        "atraso": "há 2 d",
        "recursos_titulo": "Tudo o que um item precisa, em qualquer nível",
        "recursos": [
            ("mapa", "Mapa mental", ["Arraste sub-árvores inteiras, reordene,", "recolha ramos e ajuste o zoom."]),
            ("markdown", "Notas em Markdown", ["Editor WYSIWYG: digite Markdown e veja", "o resultado formatado na hora."]),
            ("sino", "Lembretes", ["Hora exata ou só o dia, com adiar,", "concluir e aviso de atraso."]),
            ("arquivo", "Anexos", ["Selecione, arraste do Finder ou cole", "imagens direto no item."]),
            ("barra", "Barra de menu", ["Contador de pendentes sempre visível;", "um clique abre o painel."]),
            ("cadeado", "Local-first", ["Um JSON legível na sua pasta de", "usuário, com backup automático."]),
        ],
        "numeros_titulo": "KTaskList em números",
        "numeros": [
            ("R$ 0", "Gratuito", "sem compras no app nem assinatura"),
            ("0", "contas ou cadastros", "abra e comece a usar"),
            ("0", "requisições de rede", "sem nuvem, sem telemetria"),
            ("0", "permissões do sistema", "nem notificações, nem contatos"),
            ("0", "dependências externas", "Swift, SwiftUI e AppKit puros"),
            ("39", "testes automatizados", "árvore, layout, Markdown, persistência"),
        ],
    },
    "en": {
        "tagline": ["Your tasks as a mind map,", "right in the Mac menu bar."],
        "sub": "Native for macOS 14+  ·  Markdown  ·  Reminders  ·  Attachments",
        "pills": ["Free", "Open source (MIT)", "100% local"],
        "mapa": ["Project X", "Requirements", "Interviews", "Prototype", "Home", "Pay bills", "Groceries"],
        "atraso": "2 d late",
        "recursos_titulo": "Everything an item needs, at any level",
        "recursos": [
            ("mapa", "Mind map", ["Drag whole subtrees, reorder,", "collapse branches and zoom."]),
            ("markdown", "Markdown notes", ["WYSIWYG editor: type Markdown and", "see it formatted as you go."]),
            ("sino", "Reminders", ["Exact time or day only, with snooze,", "complete and overdue warnings."]),
            ("arquivo", "Attachments", ["Pick a file, drag from Finder or", "paste images straight into an item."]),
            ("barra", "Menu bar", ["Pending counter always in sight;", "one click opens the panel."]),
            ("cadeado", "Local-first", ["A readable JSON in your user", "folder, with automatic backup."]),
        ],
        "numeros_titulo": "KTaskList by the numbers",
        "numeros": [
            ("$0", "Free", "no in-app purchases, no subscription"),
            ("0", "accounts or sign-ups", "open it and start working"),
            ("0", "network requests", "no cloud, no telemetry"),
            ("0", "system permissions", "no notifications, no contacts"),
            ("0", "external dependencies", "pure Swift, SwiftUI and AppKit"),
            ("39", "automated tests", "tree, layout, Markdown, persistence"),
        ],
    },
}

CORES = ["#818cf8", "#22d3ee", "#fbbf24", "#f472b6", "#34d399", "#a78bfa"]

ICONES = {
    "mapa": '<path d="M-7 0 L6 -7 M-7 0 L6 7"/><circle cx="-8" cy="0" r="3.5" fill="#fff"/>'
            '<circle cx="7" cy="-7" r="3" fill="#fff"/><circle cx="7" cy="7" r="3" fill="#fff"/>',
    "markdown": '<path d="M-11 6 V-6 L-6 0 L-1 -6 V6 M6 -6 V6 M2 2 L6 6 L10 2"/>',
    "sino": '<path d="M-8 5 H8 L6 2 V-3 A6 6 0 0 0 -6 -3 V2 Z M-2 9 H2"/>',
    "arquivo": '<path d="M-7 -10 H2 L7 -5 V10 H-7 Z M2 -10 V-5 H7"/>',
    "barra": '<path d="M-11 -8 H11 V8 H-11 Z M-11 -3 H11"/><circle cx="6" cy="-5.5" r="1.2" fill="#fff"/>',
    "cadeado": '<path d="M-7 -1 H7 V9 H-7 Z M-4 -1 V-5 A4 4 0 0 1 4 -5 V-1"/>',
}

# ---------------------------------------------------------------- helpers


def t(x, y, texto, tam, cor, peso=400, fonte=FONTE, ancora="start"):
    return (f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" font-weight="{peso}" '
            f'fill="{cor}" text-anchor="{ancora}">{escape(texto)}</text>')


def moldura(largura, altura, titulo, corpo):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" width="{largura}" height="{altura}" role="img" aria-label="{escape(titulo)}">
<title>{escape(titulo)}</title>
<defs>
  <linearGradient id="fundo" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0f172a"/><stop offset="1" stop-color="#1e1b4b"/>
  </linearGradient>
  <linearGradient id="marca" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#6366f1"/><stop offset="1" stop-color="#22d3ee"/>
  </linearGradient>
</defs>
<rect width="{largura}" height="{altura}" rx="24" fill="url(#fundo)"/>
{corpo}
</svg>
'''


# ---------------------------------------------------------------- hero


def hero(tx):
    p = []
    # marca
    p.append('<rect x="72" y="64" width="64" height="64" rx="16" fill="url(#marca)"/>')
    p.append('<path d="M89 97 L100 108 L120 85" fill="none" stroke="#fff" stroke-width="7" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(t(156, 115, "KTaskList", 54, "#ffffff", 700))
    p.append(t(72, 188, tx["tagline"][0], 27, "#e2e8f0", 500))
    p.append(t(72, 224, tx["tagline"][1], 27, "#e2e8f0", 500))
    p.append(t(72, 268, tx["sub"], 16, "#94a3b8"))
    # pills
    x = 72
    for i, rotulo in enumerate(tx["pills"]):
        larg = int(len(rotulo) * 9.2) + 44
        cor = ["#34d399", "#818cf8", "#22d3ee"][i]
        p.append(f'<rect x="{x}" y="300" width="{larg}" height="38" rx="19" fill="{cor}" fill-opacity="0.14" '
                 f'stroke="{cor}" stroke-opacity="0.7"/>')
        p.append(f'<circle cx="{x + 20}" cy="319" r="4" fill="{cor}"/>')
        p.append(t(x + 32, 324.5, rotulo, 16, "#f1f5f9", 600))
        x += larg + 12
    p.append(t(72, 382, "github.com/khoriati/KTaskList", 15, "#7dd3fc", 400, MONO))

    # mapa mental ilustrativo
    L, H = 150, 40
    c1, c2, c3 = 680, 870, 1060
    a, b = "#818cf8", "#34d399"
    m = tx["mapa"]
    #        x   y(centro) rótulo cor concluido atrasado
    nos = [
        (c1, 130, m[0], a, False, False),   # 0 raiz 1
        (c2, 80, m[1], a, True, False),     # 1
        (c3, 80, m[2], a, False, False),    # 2
        (c2, 180, m[3], a, False, True),    # 3
        (c1, 300, m[4], b, False, False),   # 4 raiz 2
        (c2, 260, m[5], b, False, False),   # 5
        (c2, 340, m[6], b, True, False),    # 6
    ]
    arestas = [(0, 1), (1, 2), (0, 3), (4, 5), (4, 6)]
    for de, para in arestas:
        x1, y1 = nos[de][0] + L, nos[de][1]
        x2, y2 = nos[para][0], nos[para][1]
        mx = (x1 + x2) / 2
        p.append(f'<path d="M{x1} {y1} C{mx} {y1}, {mx} {y2}, {x2} {y2}" fill="none" stroke="{nos[de][3]}" '
                 f'stroke-width="2.5" stroke-opacity="0.85"/>')
    for x, y, rotulo, cor, feito, atrasado in nos:
        borda = "#f87171" if atrasado else cor
        op = "0.55" if feito else "1"
        p.append(f'<g opacity="{op}">')
        p.append(f'<rect x="{x}" y="{y - H / 2}" width="{L}" height="{H}" rx="10" fill="#1e293b" '
                 f'stroke="{borda}" stroke-width="{2 if atrasado else 1.5}"/>')
        if feito:
            p.append(f'<circle cx="{x + 19}" cy="{y}" r="8" fill="{cor}"/>')
            p.append(f'<path d="M{x + 15} {y} L{x + 18} {y + 3} L{x + 23.5} {y - 3.5}" fill="none" stroke="#0f172a" '
                     'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            p.append(f'<circle cx="{x + 19}" cy="{y}" r="7.5" fill="none" stroke="#94a3b8" stroke-width="1.5"/>')
        p.append(t(x + 35, y + 5, rotulo, 14.5, "#f1f5f9", 500))
        p.append('</g>')
        if atrasado:
            p.append(t(x + L / 2, y + H / 2 + 18, tx["atraso"], 12.5, "#f87171", 600, ancora="middle"))
    return moldura(1280, 420, "KTaskList — " + " ".join(tx["tagline"]), "\n".join(p))


# ---------------------------------------------------------------- grades

COLUNAS = [40, 448, 856]
LARG_CARTAO = 384


def recursos(tx):
    p = [t(640, 62, tx["recursos_titulo"], 28, "#ffffff", 700, ancora="middle")]
    for i, (icone, titulo, linhas) in enumerate(tx["recursos"]):
        x, y = COLUNAS[i % 3], 100 + (i // 3) * 168
        cor = CORES[i]
        p.append(f'<rect x="{x}" y="{y}" width="{LARG_CARTAO}" height="144" rx="16" fill="#ffffff" '
                 f'fill-opacity="0.045" stroke="#ffffff" stroke-opacity="0.12"/>')
        p.append(f'<circle cx="{x + 46}" cy="{y + 46}" r="24" fill="{cor}" fill-opacity="0.22" stroke="{cor}"/>')
        p.append(f'<g transform="translate({x + 46} {y + 46})" fill="none" stroke="#fff" stroke-width="2" '
                 f'stroke-linecap="round" stroke-linejoin="round">{ICONES[icone]}</g>')
        p.append(t(x + 86, y + 53, titulo, 21, "#ffffff", 700))
        for j, linha in enumerate(linhas):
            p.append(t(x + 24, y + 98 + j * 22, linha, 15.5, "#cbd5e1"))
    return moldura(1280, 460, tx["recursos_titulo"], "\n".join(p))


def numeros(tx):
    p = [t(640, 62, tx["numeros_titulo"], 28, "#ffffff", 700, ancora="middle")]
    for i, (valor, rotulo, detalhe) in enumerate(tx["numeros"]):
        x, y = COLUNAS[i % 3], 100 + (i // 3) * 164
        cor = CORES[(i + 4) % len(CORES)]
        p.append(f'<rect x="{x}" y="{y}" width="{LARG_CARTAO}" height="140" rx="16" fill="#ffffff" '
                 f'fill-opacity="0.045" stroke="#ffffff" stroke-opacity="0.12"/>')
        p.append(f'<rect x="{x}" y="{y + 24}" width="4" height="92" rx="2" fill="{cor}"/>')
        p.append(t(x + 28, y + 66, valor, 46, cor, 800))
        p.append(t(x + 28, y + 98, rotulo, 19, "#ffffff", 600))
        p.append(t(x + 28, y + 121, detalhe, 14.5, "#94a3b8"))
    return moldura(1280, 452, tx["numeros_titulo"], "\n".join(p))


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    for idioma, tx in TEXTOS.items():
        for nome, funcao in (("hero", hero), ("recursos", recursos), ("numeros", numeros)):
            arquivo = DESTINO / f"{nome}-{idioma}.svg"
            arquivo.write_text(funcao(tx), encoding="utf-8")
            print(f"gerado: {arquivo.relative_to(DESTINO.parent.parent)}")


if __name__ == "__main__":
    main()
