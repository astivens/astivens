#!/usr/bin/env python3
"""Genera telemetry.svg: un monitor de sistema estilo btop/htop con metricas reales.

Un solo lienzo ancho con borde doble de terminal, barras de progreso ASCII/Unicode
y la misma paleta que readmefetch.svg (GitHub Dark). Autohospedado: sin servicios
de terceros.

Usage: python3 scripts/make_telemetry.py <out.svg>
"""
import json
import subprocess
import sys

W, H = 880, 336
PAD = 14

BG = "#0d1117"
PANEL = "#161b22"
BORDER = "#30363d"
FG = "#f0f6fc"
MUTED = "#8b949e"
BLUE = "#58a6ff"
GREEN = "#3fb950"
AMBER = "#d29922"
RED = "#e43717"
PURPLE = "#bc8cff"
CYAN = "#39c5cf"

BAR_FULL = "█"
BAR_EMPTY = "░"

# Paleta de GitHub para las barras de lenguaje
LANG_COLOR = {
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "Python": "#3572A5",
    "C++": "#f34b7d",
    "Rust": "#dea584",
    "Dart": "#00B4AB",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Shell": "#89e051",
    "TeX": "#3D6117",
    "Other": "#8b949e",
}


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def fetch_graphql(query):
    out = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True, text=True, check=True,
    ).stdout
    return json.loads(out)["data"]["user"]


def fetch_languages():
    """Bytes de codigo real por lenguaje, via Github-Studio (cuenta el source, no artefactos)."""
    try:
        out = subprocess.run(
            ["curl", "-sf", "--max-time", "60",
             "http://127.0.0.1:8799/api/languages?username=astivens&theme=auto"
             "&layout=chips&langs_count=12&other=true&legend=false&percentages=true"],
            capture_output=True, text=True, check=True,
        ).stdout
        import re
        pct = {}
        for m in re.finditer(r'>([A-Za-z+#]+)\s+([0-9.]+)%<', out):
            pct[m.group(1)] = float(m.group(2))
        if pct:
            return pct
    except Exception:
        pass
    return {}


def bar(pct, width, color):
    filled = int(round(pct / 100 * width))
    return (f'<text x="{PAD + 150}" y="{0}" fill="{color}" font-size="12">'
            f'{BAR_FULL * filled}{BAR_EMPTY * (width - filled)}</text>')


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "telemetry.svg"

    user = fetch_graphql("""
    query { user(login:"astivens") {
      contributionsCollection { totalCommitContributions }
      pullRequests(first:1, states:MERGED) { totalCount }
      repositories(first:1, ownerAffiliations:OWNER) { totalCount }
      followers { totalCount }
      repositoriesContributedTo(first:20, contributionTypes:[COMMIT]) { totalCount }
    } }
    """)

    commits = user["contributionsCollection"]["totalCommitContributions"]
    prs = user["pullRequests"]["totalCount"]
    repos = user["repositories"]["totalCount"]
    external = user["repositoriesContributedTo"]["totalCount"]

    langs = fetch_languages()
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:7]

    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'viewBox="0 0 {W} {H}" role="img" aria-label="Metricas del perfil de Anuar Sierra">')
    # Auto light/dark: CSS vars + media query, mismo patron que readmefetch.svg
    css_dark = (f':root{{--bg:{BG};--panel:{PANEL};--border:{BORDER};--fg:{FG};--muted:{MUTED}}}')
    css_light = (f'@media (prefers-color-scheme:light){{:root{{--bg:#ffffff;--panel:#f6f8fa;'
                 f'--border:#d0d7de;--fg:#1f2328;--muted:#656d76}}}}')
    s.append(f'<style>{css_dark}{css_light}'
             f'.bg{{fill:var(--bg)}}.panel{{fill:var(--panel)}}.bd{{stroke:var(--border)}}'
             f'.fg{{fill:var(--fg)}}.muted{{fill:var(--muted)}}</style>')
    s.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="4" class="bg" stroke="var(--border)"/>')
    s.append(f'<rect x="4.5" y="4.5" width="{W-9}" height="{H-9}" rx="2" fill="none" stroke="var(--border)" opacity="0.45"/>')

    # ---- title bar ----
    s.append(f'<rect x="4.5" y="4.5" width="{W-9}" height="26" rx="2" class="panel"/>')
    for i, col in enumerate((RED, AMBER, GREEN)):
        s.append(f'<circle cx="{20 + i*17}" cy="17.5" r="5.5" fill="{col}"/>')
    s.append(f'<text x="{W/2}" y="22" class="muted" font-size="12" font-family="ui-monospace,Menlo,Consolas,monospace" '
             f'text-anchor="middle" font-weight="600">anuar@github ~ telemetry</text>')

    # ---- metric tiles ----
    tiles = [
        ("COMMITS", str(commits), GREEN),
        ("PRS", str(prs), BLUE),
        ("REPOS", str(repos), AMBER),
        ("EXTERNAL", str(external), PURPLE),
    ]
    tw = (W - PAD * 2 - 12) // len(tiles)
    for i, (label, val, col) in enumerate(tiles):
        x = PAD + i * (tw + 4)
        s.append(f'<rect x="{x}" y="40" width="{tw}" height="52" rx="3" class="panel" stroke="var(--border)"/>')
        s.append(f'<text x="{x + tw/2}" y="60" class="muted" font-size="10" font-family="ui-monospace,Menlo,monospace" '
                 f'text-anchor="middle">{label}</text>')
        s.append(f'<text x="{x + tw/2}" y="82" fill="{col}" font-size="22" font-family="ui-monospace,Menlo,monospace" '
                 f'text-anchor="middle" font-weight="700">{val}</text>')

    # ---- languages section ----
    ly = 112
    s.append(f'<text x="{PAD}" y="{ly}" class="fg" font-size="11" font-family="ui-monospace,Menlo,monospace" '
             f'font-weight="700">LANGUAGES</text>')
    s.append(f'<text x="{W - PAD}" y="{ly}" class="muted" font-size="11" font-family="ui-monospace,Menlo,monospace" '
             f'text-anchor="end">by source bytes</text>')
    s.append(f'<line x1="{PAD}" y1="{ly+6}" x2="{W-PAD}" y2="{ly+6}" stroke="var(--border)"/>')

    bar_x = PAD + 132
    bar_w = 380          # px reales de la barra
    bar_chars = int(bar_w / 8.4)   # el caracter de bloque ocupa ~8.4px a font-size 12
    for i, (name, pct) in enumerate(top):
        y = ly + 26 + i * 24
        col = LANG_COLOR.get(name, MUTED)
        s.append(f'<text x="{PAD}" y="{y}" class="fg" font-size="12" font-family="ui-monospace,Menlo,monospace">{esc(name)}</text>')
        filled = int(round(pct / 100 * bar_chars))
        s.append(f'<text x="{bar_x}" y="{y}" fill="{col}" font-size="12" font-family="ui-monospace,Menlo,monospace">'
                 f'{BAR_FULL * filled}{BAR_EMPTY * (bar_chars - filled)}</text>')
        s.append(f'<text x="{bar_x + bar_w + 12}" y="{y}" fill="{col}" font-size="12" '
                 f'font-family="ui-monospace,Menlo,monospace" font-weight="700">{pct:.1f}%</text>')

    # ---- footer ----
    fy = H - 14
    s.append(f'<line x1="{PAD}" y1="{fy-16}" x2="{W-PAD}" y2="{fy-16}" stroke="var(--border)"/>')
    s.append(f'<text x="{PAD}" y="{fy}" class="muted" font-size="11" font-family="ui-monospace,Menlo,monospace">'
             f'rust · c++ · typescript · python · linux · docker</text>')
    s.append(f'<text x="{W - PAD}" y="{fy}" fill="{GREEN}" font-size="11" font-family="ui-monospace,Menlo,monospace" '
             f'text-anchor="end">● online</text>')

    s.append('</svg>')

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(s))
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
