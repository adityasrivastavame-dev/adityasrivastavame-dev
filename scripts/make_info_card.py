import os
from html import escape

OUTPUT = "info-card.svg"
STATIC = os.getenv("STATIC") == "1"

HEADER = "aditya@github"
ROWS = [
    ("Now", "Building cool things with code"),
    ("Prev", "Developer & Student"),
    ("Stack", "Python · JavaScript · SQL"),
    ("Highlights", "Open-source & Hackathons"),
]

width, height = 490, 380
row_nodes = []
for i, (key, val) in enumerate(ROWS):
    y = 95 + i * 44
    delay = round(0.15 + i * 0.14, 2)
    style = "" if STATIC else f' style="animation-delay:{delay}s"'
    cls = "row-static" if STATIC else "row"
    row_nodes.append(
        f'<g class="{cls}"{style}>'
        f'<text x="24" y="{y}" class="key">{escape(key)}</text>'
        f'<text x="135" y="{y}" class="val">{escape(val)}</text>'
        f'</g>'
    )

palette = ["#ff5555", "#50fa7b", "#f1fa8c", "#bd93f9", "#ff79c6", "#8be9fd"]
swatches = "".join(
    f'<rect x="{24 + i * 28}" y="{height - 46}" width="20" height="14" rx="2" fill="{c}" />'
    for i, c in enumerate(palette)
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    .bg {{ fill: #0d1117; stroke: #21262d; stroke-width: 1; }}
    .bar {{ fill: #161b22; }}
    .title {{ fill: #58a6ff; font: 700 14px ui-monospace, monospace; }}
    .sep {{ stroke: #30363d; stroke-width: 1; }}
    .key {{ fill: #7ee787; font: 700 13px ui-monospace, monospace; }}
    .val {{ fill: #c9d1d9; font: 400 13px ui-monospace, monospace; }}
    .row {{ opacity: 0; animation: slideIn 0.35s ease forwards; }}
    .row-static {{ opacity: 1; }}
    @keyframes slideIn {{
      from {{ opacity: 0; transform: translateX(-8px); }}
      to   {{ opacity: 1; transform: translateX(0); }}
    }}
  </style>
  <rect width="100%" height="100%" rx="8" class="bg" />
  <rect width="100%" height="32" rx="8" class="bar" />
  <circle cx="18" cy="16" r="5" fill="#ff5f56" />
  <circle cx="36" cy="16" r="5" fill="#ffbd2e" />
  <circle cx="54" cy="16" r="5" fill="#27c93f" />
  <text x="24" y="60" class="title">{escape(HEADER)}</text>
  <line x1="24" y1="70" x2="{width - 24}" y2="70" class="sep" />
  {''.join(row_nodes)}
  {swatches}
</svg>"""

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(svg)
print(f"Wrote {OUTPUT}")
