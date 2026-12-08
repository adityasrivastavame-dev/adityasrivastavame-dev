import json

with open("data/contributions.json", encoding="utf-8") as f:
    data = json.load(f)

days = data["days"]
PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]

active_counts = sorted(d["count"] for d in days if d["count"] > 0)
neon_threshold = active_counts[int(len(active_counts) * 0.95)] if active_counts else 9999

cell, gap = 12, 3
pad_x, pad_top, pad_bottom = 26, 20, 42
cols = (len(days) + 6) // 7
width = 860
height = pad_top + 7 * (cell + gap) + pad_bottom
start_x = (width - (cols * (cell + gap) - gap)) / 2

rects = []
for idx, d in enumerate(days):
    col, row = divmod(idx, 7)
    x = start_x + col * (cell + gap)
    y = pad_top + row * (cell + gap)
    lvl = 5 if d["count"] >= neon_threshold else min(d["level"], 4)
    delay = round((col + row * 1.5) * 0.018, 3)
    rects.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" '
        f'fill="{PALETTE[lvl]}" class="box" style="animation-delay:{delay}s" />'
    )

legend_y = height - 22
legend_x = width - 195
legend = [f'<text x="{legend_x - 32}" y="{legend_y + 10}" class="meta">Less</text>']
for i, color in enumerate(PALETTE):
    legend.append(
        f'<rect x="{legend_x + i * 16}" y="{legend_y}" width="12" height="12" rx="2" fill="{color}" />'
    )
legend.append(f'<text x="{legend_x + len(PALETTE) * 16 + 6}" y="{legend_y + 10}" class="meta">More</text>')

footer = (
    f'<text x="{start_x:.1f}" y="{legend_y + 10}" class="meta">'
    f'{data["total"]:,} contributions in the last year · '
    f'longest streak: {data["longest_streak"]}d</text>'
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    .bg {{ fill: #0d1117; stroke: #21262d; stroke-width: 1; }}
    .meta {{ fill: #8b949e; font: 11px ui-monospace, monospace; }}
    .box {{ opacity: 0; animation: dropIn 0.25s ease forwards; }}
    @keyframes dropIn {{
      from {{ opacity: 0; transform: translateY(-4px); }}
      to   {{ opacity: 1; transform: translateY(0); }}
    }}
  </style>
  <rect width="100%" height="100%" rx="8" class="bg" />
  {''.join(rects)}
  {footer}
  {''.join(legend)}
</svg>"""

with open("contrib-heatmap.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("Wrote contrib-heatmap.svg")
