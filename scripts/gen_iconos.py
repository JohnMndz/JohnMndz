"""Genera assets/stack/<slug>.svg: íconos con el mismo estilo que skillicons.dev
(baldosa #242938, 256 px, esquinas de 60) para las tecnologías que skillicons no tiene.

Cada archivo incluye a la izquierda el mismo hueco (44) que skillicons deja entre íconos,
así se pueden poner pegados a la tira de skillicons sin espacios en el HTML.

Uso: python scripts/gen_iconos.py <ruta del portafolio>
"""
import pathlib
import re
import sys
import urllib.request

PORTA = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "stack"
SI = "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/{}.svg"
DOKPLOY = "https://raw.githubusercontent.com/Dokploy/dokploy/canary/apps/dokploy/public/logo.svg"

# slug de salida: (origen, clave, color). Colores oscuros se cambian por uno legible sobre #242938.
ICONOS = {
    "hotwire": ("si", "hotwire", "#FFE801"),
    "pwa": ("si", "pwa", "#A78BFA"),
    "capacitor": ("si", "capacitor", "#53B9FF"),
    "claude": ("porta", "Claude", "#D97757"),
    "gemini": ("porta", "Gemini", "#8E75B2"),
    "langchain": ("si", "langchain", "#FFFFFF"),
    "n8n": ("si", "n8n", "#EA4B71"),
    "evolution-api": ("porta", "Evolution API", "#25D366"),
    "dokploy": ("dokploy", None, "#FFFFFF"),
    "traefik": ("si", "traefikproxy", "#24A1C1"),
}


def bajar(url: str) -> str:
    with urllib.request.urlopen(url, timeout=20) as r:
        return r.read().decode()


def ruta_porta(clave: str) -> str:
    ts = (PORTA / "src/lib/data/iconosTecnologias.ts").read_text(encoding="utf-8")
    m = re.search(r"['\"]?" + re.escape(clave) + r"['\"]?:\s*\{\s*ruta:\s*'([^']+)'", ts)
    if not m:
        raise SystemExit(f"No encontré {clave} en el portafolio")
    return m.group(1)


def interior(origen: str, clave: str | None, color: str) -> str:
    """Devuelve un <svg> anidado de 150x150 centrado en la baldosa."""
    if origen == "dokploy":
        src = bajar(DOKPLOY)
        caminos = "".join(
            f'<path d="{d}"/>' for d in re.findall(r'\sd="([^"]+)"', src)
        )
        return f'<svg x="53" y="53" width="150" height="150" viewBox="0 0 600 600" fill="{color}" fill-rule="evenodd">{caminos}</svg>'
    d = ruta_porta(clave) if origen == "porta" else re.search(r'\sd="([^"]+)"', bajar(SI.format(clave))).group(1)
    return f'<svg x="53" y="53" width="150" height="150" viewBox="0 0 24 24" fill="{color}"><path d="{d}"/></svg>'


OUT.mkdir(parents=True, exist_ok=True)
for slug, (origen, clave, color) in ICONOS.items():
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="256" viewBox="-44 0 300 256">'
        f'<rect width="256" height="256" rx="60" fill="#242938"/>{interior(origen, clave, color)}</svg>\n'
    )
    (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")
    print(slug)
