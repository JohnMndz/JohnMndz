"""Genera assets/header-dark.svg y header-light.svg con las fuentes del portafolio incrustadas."""
import base64
import pathlib
import sys

PORTA = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
FONTS = PORTA / "node_modules"


def b64(rel: str) -> str:
    return base64.b64encode((FONTS / rel).read_bytes()).decode()


FACES = f"""
@font-face{{font-family:'G';font-weight:100 900;src:url(data:font/woff2;base64,{b64('@fontsource-variable/geist/files/geist-latin-wght-normal.woff2')}) format('woff2')}}
@font-face{{font-family:'GM';font-weight:100 900;src:url(data:font/woff2;base64,{b64('@fontsource-variable/geist-mono/files/geist-mono-latin-wght-normal.woff2')}) format('woff2')}}
@font-face{{font-family:'IS';font-style:italic;src:url(data:font/woff2;base64,{b64('@fontsource/instrument-serif/files/instrument-serif-latin-400-italic.woff2')}) format('woff2')}}
"""

WORDS = ["apps full-stack", "asistentes con RAG", "flujos con n8n", "infraestructura propia"]

THEMES = {
    "dark": dict(
        bg="#060709", surface="#0b0c0f", border="#1d1f26", ink_top="#ffffff", ink_bot="#5d6370",
        soft="#9aa0ac", faint="#5d6370", lime="#c8f550", acc1="#ddff85", acc2="#c8f550", acc3="#4fe3d0",
        grid="#ffffff", grid_op="0.035", glow_op="0.22", arc_op="0.55",
    ),
    "light": dict(
        bg="#f7f8fa", surface="#ffffff", border="#e3e5ea", ink_top="#0b0c0f", ink_bot="#5d6370",
        soft="#4b515c", faint="#7a808c", lime="#789c1d", acc1="#789c1d", acc2="#5f8a12", acc3="#0f9e8c",
        grid="#0b0c0f", grid_op="0.05", glow_op="0.18", arc_op="0.45",
    ),
}


def svg(t: dict) -> str:
    w, h = 1200, 400
    n = len(WORDS)
    period = 2.6 * n
    step = 100 / n
    # Cada palabra visible 1/n del ciclo, con fundido corto (solo opacity).
    keyframes = []
    for i in range(n):
        a = i * step
        b = a + step
        f = 4
        keyframes.append(
            f"@keyframes w{i}{{0%,{max(a-0.01,0):.2f}%{{opacity:0}}{a+f:.2f}%,{b-f:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}}}"
            if i else
            f"@keyframes w0{{0%,{b-f:.2f}%{{opacity:1}}{b:.2f}%,{100-f:.2f}%{{opacity:0}}100%{{opacity:1}}}}"
        )
    words = "\n".join(
        f'<text class="w" style="animation-name:w{i}" x="0" y="0">{wd}</text>' for i, wd in enumerate(WORDS)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="John Mendoza — Desarrollador de software: full-stack web, IA aplicada y automatización">
<defs>
<style>{FACES}
.sans{{font-family:'G',ui-sans-serif,system-ui,sans-serif}}
.mono{{font-family:'GM',ui-monospace,monospace}}
.serif{{font-family:'IS',Georgia,serif;font-style:italic}}
.w{{font-family:'IS',Georgia,serif;font-style:italic;font-size:38px;fill:url(#acento);opacity:0;animation:{period}s linear infinite}}
.w:first-child{{opacity:1}}
.dot{{animation:latido 2.4s ease-in-out infinite}}
@keyframes latido{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
{''.join(keyframes)}
@media (prefers-reduced-motion:reduce){{.w,.dot{{animation:none}}.w{{opacity:0}}.w:first-child{{opacity:1}}}}
</style>
<linearGradient id="tinta" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['ink_top']}"/><stop offset=".4" stop-color="{t['ink_top']}"/><stop offset="1.4" stop-color="{t['ink_bot']}"/></linearGradient>
<linearGradient id="acento" x1="0" y1="0" x2="1" y2=".18"><stop offset="0" stop-color="{t['acc1']}"/><stop offset=".35" stop-color="{t['acc2']}"/><stop offset="1" stop-color="{t['acc3']}"/></linearGradient>
<radialGradient id="glowA" cx="0.82" cy="0.15" r="0.55"><stop offset="0" stop-color="{t['acc2']}" stop-opacity="{t['glow_op']}"/><stop offset="1" stop-color="{t['acc2']}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB" cx="0.98" cy="0.9" r="0.5"><stop offset="0" stop-color="{t['acc3']}" stop-opacity="{t['glow_op']}"/><stop offset="1" stop-color="{t['acc3']}" stop-opacity="0"/></radialGradient>
<linearGradient id="arco" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['acc2']}" stop-opacity="0"/><stop offset=".45" stop-color="{t['acc2']}" stop-opacity="{t['arc_op']}"/><stop offset=".75" stop-color="{t['acc3']}" stop-opacity="{t['arc_op']}"/><stop offset="1" stop-color="{t['acc3']}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}"/></pattern>
<linearGradient id="fadeGrid" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity="1"/></linearGradient>
<mask id="mGrid"><rect width="{w}" height="{h}" fill="url(#fadeGrid)"/></mask>
<clipPath id="r"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#r)">
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#mGrid)"/>
<rect width="{w}" height="{h}" fill="url(#glowA)"/>
<rect width="{w}" height="{h}" fill="url(#glowB)"/>
<ellipse cx="760" cy="1150" rx="900" ry="780" fill="none" stroke="url(#arco)" stroke-width="1.5"/>

<g transform="translate(64 58)">
<rect width="272" height="34" rx="17" fill="{t['surface']}" stroke="{t['border']}"/>
<circle class="dot" cx="20" cy="17" r="4.5" fill="{t['lime']}"/>
<text class="sans" x="36" y="22" font-size="14" fill="{t['soft']}">Abierto a nuevas oportunidades</text>
</g>

<text class="sans" x="60" y="182" font-size="92" font-weight="600" letter-spacing="-5" fill="url(#tinta)">John Mendoza<tspan fill="{t['lime']}">.</tspan></text>

<text class="sans" x="64" y="254" font-size="28" letter-spacing="-0.6" fill="{t['soft']}">Desarrollo</text>
<g transform="translate(206 254)">
{words}
</g>
<text class="sans" x="64" y="296" font-size="28" letter-spacing="-0.6" fill="{t['soft']}">y orquesto procesos que corren solos.</text>

<g class="mono" font-size="13" letter-spacing="1.3" fill="{t['faint']}">
<text x="64" y="356">SVELTEKIT · SYMFONY · N8N · CLAUDE API</text>
<text x="{w-64}" y="356" text-anchor="end">GUAYAQUIL, ECUADOR</text>
</g>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="21.5" fill="none" stroke="{t['border']}"/>
</svg>
"""


(OUT / "assets").mkdir(parents=True, exist_ok=True)
for name, theme in THEMES.items():
    p = OUT / "assets" / f"header-{name}.svg"
    p.write_text(svg(theme), encoding="utf-8")
    print(p, p.stat().st_size)

# Botón "Ver mi portafolio": mismo estilo que el botón sólido del portafolio (lima, texto oscuro).
GEIST = FACES.split("\n")[1]
CTA = f"""<svg xmlns="http://www.w3.org/2000/svg" width="416" height="96" viewBox="0 0 416 96" role="img" aria-label="Ver mi portafolio">
<defs><style>{GEIST}</style>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ddff85"/><stop offset="1" stop-color="#c8f550"/></linearGradient></defs>
<rect width="416" height="96" rx="48" fill="url(#b)"/>
<text x="48" y="59" font-family="G,ui-sans-serif,system-ui,sans-serif" font-size="30" font-weight="600" letter-spacing="-0.6" fill="#060709">Ver mi portafolio</text>
<circle cx="356" cy="48" r="28" fill="#060709"/>
<path d="M345 48h22m-8-8 8 8-8 8" fill="none" stroke="#c8f550" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""
(OUT / "assets" / "cta.svg").write_text(CTA, encoding="utf-8")
print("cta")
