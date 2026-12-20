"""Genera el ícono de «Mi dinero»: monograma M grabado en plata sobre negro.
Uso: python herramientas/icono.py  -> escribe icons/icon.svg e icons/icon-maskable.svg
"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "icons"
OUT.mkdir(exist_ok=True)
CX, CY = 256, 256


def ellipse_band(rx, ry, amp, lobes, phase, steps=720):
    """Curva tipo guilloche que ondula alrededor de una elipse."""
    pts = []
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        k = 1 + amp * math.sin(lobes * t + phase)
        pts.append((CX + rx * k * math.cos(t), CY + ry * k * math.sin(t)))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def serif(x1, x2, y, up, s1, s2):
    """Remate con escuadra curva: barra de x1 a x2 en la línea y, abrazando el asta s1..s2."""
    h, b = 5, 11  # grosor del remate y alto de la escuadra
    # el remate de arriba crece hacia abajo; el de abajo, hacia arriba
    yb, yt = (y + h, y + h + b) if up else (y - h, y - h - b)
    return (f"M{x1} {y} L{x2} {y} L{x2} {yb} Q{s2 + 3} {yb} {s2} {yt} "
            f"L{s1} {yt} Q{s1 - 3} {yb} {x1} {yb} Z")


def monogram():
    top, base = 181, 331
    parts = [
        f"M176 {top} L187 {top} L183 {base} L172 {base} Z",          # asta izquierda (fina)
        f"M179 {top} L211 {top} L262 {base} L250 {base} Z",          # diagonal gruesa
        f"M250 {base} L262 {base} L333 {top} L322 {top} Z",          # diagonal fina
        f"M322 {top} L348 {top} L349 {base} L323 {base} Z",          # asta derecha (gruesa)
        f"M250 {base} L262 {base} L256 342 Z",                       # vértice
        serif(160, 197, base, False, 172, 183),                      # remate inferior izq.
        serif(309, 363, base, False, 323, 349),                      # remate inferior der.
        serif(160, 190, top, True, 176, 187),                        # remate superior izq.
        serif(318, 362, top, True, 322, 348),                        # remate superior der.
    ]
    return " ".join(parts)


def build(maskable=False):
    m = monogram()
    bands = "".join(
        f'<path d="{ellipse_band(140, 178, 0.035, 36, p)}"/>' for p in (0, 0.9, 1.8, 2.7, 3.6, 4.5)
    )
    hatch = "".join(f'<path d="M60 {y}H452"/>' for y in range(60, 452, 4))
    frame = "" if maskable else (
        '<rect x="26" y="26" width="460" height="460" rx="78" fill="none" stroke="url(#ag)" stroke-width="2.5"/>'
        '<rect x="38" y="38" width="436" height="436" rx="68" fill="none" stroke="#c9c9cf" stroke-opacity=".28" stroke-width="1"/>'
    )
    scale = 'transform="translate(256 256) scale(.8) translate(-256 -256)"' if maskable else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%">
<defs>
  <radialGradient id="bg" cx="50%" cy="42%" r="70%"><stop offset="0" stop-color="#1a1a1e"/><stop offset=".6" stop-color="#0b0b0d"/><stop offset="1" stop-color="#030304"/></radialGradient>
  <linearGradient id="ag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2f2f4"/><stop offset=".35" stop-color="#8d8d96"/><stop offset=".6" stop-color="#e4e4e8"/><stop offset="1" stop-color="#6f6f78"/></linearGradient>
  <linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfbfc"/><stop offset=".45" stop-color="#b9b9c1"/><stop offset=".55" stop-color="#e9e9ee"/><stop offset="1" stop-color="#85858e"/></linearGradient>
  <clipPath id="ov"><ellipse cx="256" cy="256" rx="124" ry="160"/></clipPath>
</defs>
<rect width="512" height="512" fill="url(#bg)"/>
{frame}
<g {scale}>
  <g clip-path="url(#ov)" stroke="#ffffff" stroke-opacity=".05" stroke-width="1">{hatch}</g>
  <g fill="none" stroke="url(#ag)" stroke-width=".9" stroke-opacity=".7">{bands}</g>
  <ellipse cx="256" cy="256" rx="124" ry="160" fill="none" stroke="url(#ag)" stroke-width="2.2"/>
  <ellipse cx="256" cy="256" rx="162" ry="203" fill="none" stroke="url(#ag)" stroke-width="2.2"/>
  <ellipse cx="256" cy="256" rx="168" ry="209" fill="none" stroke="#c9c9cf" stroke-opacity=".3" stroke-width="1"/>
  <path d="{m}" fill="#000" fill-opacity=".75" transform="translate(0 4)"/>
  <path d="{m}" fill="url(#mg)"/>
  <path d="{m}" fill="none" stroke="#ffffff" stroke-opacity=".35" stroke-width=".8"/>
</g>
</svg>'''


(OUT / "icon.svg").write_text(build(), encoding="utf-8")
(OUT / "icon-maskable.svg").write_text(build(maskable=True), encoding="utf-8")
print("ok", OUT)
