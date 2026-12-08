import os
from html import escape

OUTPUT = "info-card.svg"
STATIC = os.getenv("STATIC") == "1"

HEADER = "aditya@github"
SUB = "──────────────────────────────────────────"
SECTIONS = [
    ("Now", "Computer Engineering · Building AI & web apps"),
    ("Focus", "Product Architecture · UI/UX · AI Systems"),
    ("Stack", "Python · JavaScript · SQL · Git"),
    ("Location", "Italy (UTC+1)"),
    ("Status", "Last time I was conscious, I was learning ;)"),
    ("X", "@AdityaSri_me"),
    ("Email", "adityasrivastava.me@gmail.com"),
]

width, height = 490, 380
row_nodes = []
for i, (key, val) in enumerate(SECTIONS):
    y = 92 + i * 32
    delay = round(0.12 + i * 0.1, 2)
    style = "" if STATIC else f' style="animation-delay:{delay}s"'
    cls = "row-static" if STATIC else "row"
    row_nodes.append(
        f'<g class="{cls}"{style}>'
        f'<text x="24" y="{y}" class="key">{escape(key)}</text>'
        f'<text x="112" y="{y}" class="sep-dot">:</text>'
        f'<text x="128" y="{y}" class="val">{escape(val)}</text>'
        f'</g>'
    )

palette = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]
swatches = "".join(
    f'<rect x="{24 + i * 26}" y="{height - 42}" width="20" height="12" rx="2" fill="{c}" />'
    for i, c in enumerate(palette)
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    .bg {{ fill: #050505; }}
    .prompt {{ fill: #39d353; font: 700 13px ui-monospace, monospace; }}
    .cmd {{ fill: #e6edf3; font: 700 13px ui-monospace, monospace; }}
    .sub {{ fill: #30363d; font: 12px ui-monospace, monospace; }}
    .key {{ fill: #39d353; font: 700 12.5px ui-monospace, monospace; }}
    .sep-dot {{ fill: #484f58; font: 12.5px ui-monospace, monospace; }}
    .val {{ fill: #c9d1d9; font: 400 12.5px ui-monospace, monospace; }}
    .row {{ opacity: 0; animation: slideIn 0.3s ease forwards; }}
    .row-static {{ opacity: 1; }}
    @keyframes slideIn {{
      from {{ opacity: 0; transform: translateX(-6px); }}
      to   {{ opacity: 1; transform: translateX(0); }}
    }}
  </style>
  <rect width="100%" height="100%" rx="6" class="bg" />
  <text x="24" y="38" class="prompt">{escape(HEADER)}</text>
  <text x="135" y="38" class="cmd">~ $ neofetch</text>
  <text x="24" y="58" class="sub">{SUB}</text>
  {''.join(row_nodes)}
  {swatches}
</svg>"""

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(svg)
print(f"Wrote {OUTPUT}")
