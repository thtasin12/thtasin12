"""Restyle the Platane/snk SVGs: card background, profile colours, no bottom bar."""
import re
from pathlib import Path

THEMES = {
    "profile/snake-dark.svg": dict(bg="#1a1b27", border="#2f334d",
        dots=["#25283b", "#41396e", "#6250a8", "#8d6fd8", "#c3a0ff"],
        snake=["#5eead4", "#38bdae", "#4aa8d8", "#70a5fd"]),
    "profile/snake.svg": dict(bg="#f6f8fa", border="#d0d7de",
        dots=["#e6e9ef", "#ddd0f7", "#b99cf0", "#8b5cf6", "#5b21b6"],
        snake=["#0f766e", "#0d8a80", "#0b7da8", "#0969da"]),
}

for name, t in THEMES.items():
    path = Path(name)
    svg = path.read_text()
    if 'id="card"' in svg:  # already styled
        continue
    svg = re.sub(r'<rect class="u [^>]*/>', "", svg)  # progress bar
    svg = re.sub(r'viewBox="[^"]*" width="\d+" height="\d+"',
                 'viewBox="-16 -32 880 168" width="880" height="168"', svg, count=1)
    css = ":root{--cb:transparent;--ce:%s;" % t["dots"][0]
    css += "".join(f"--c{i}:{c};" for i, c in enumerate(t["dots"])) + "}"
    css += "".join(f".s.s{i}{{fill:{c}}}" for i, c in enumerate(t["snake"]))
    card = (f'<rect id="card" x="-15.5" y="-31.5" width="879" height="167" rx="14" '
            f'fill="{t["bg"]}" stroke="{t["border"]}"/>')
    svg = svg.replace("</style>", f"</style><style>{css}</style>{card}", 1)
    path.write_text(svg)
