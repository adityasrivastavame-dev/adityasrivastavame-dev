import json
from datetime import datetime

with open("data/contributions.json", encoding="utf-8") as f:
    data = json.load(f)

days = data["days"]
PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]

active_counts = sorted(d["count"] for d in days if d["count"] > 0)
neon_threshold = active_counts[int(len(active_counts) * 0.95)] if active_counts else 9999

cell, gap = 12, 3
pad_top, pad_bottom = 34, 42
cols = (len(days) + 6) // 7
width = 860
height = pad_top + 7 * (cell + gap) + pad_bottom
start_x = 44

rects, months_seen, month_labels = [], set(), []
for idx, d in enumerate(days):
    col, row = divmod(idx, 7)
    x = start_x + col * (cell + gap)
    y = pad_top + row * (cell + gap)
    lvl = 5 if d["count"] >= neon_threshold else min(d["level"], 4)
    delay = round((col + row * 1.5) * 0.015, 3)
    rects.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" '
        f'fill="{PALETTE[lvl]}" class="box" style="animation-delay:{delay}s" />'
    )
    if row == 0:
        ym = d["date"][:7]
        if ym not in months_seen:
            months_seen.add(ym)
            label = datetime.strptime(ym, "%Y-%m").strftime("%b")
            month_labels.append(f'<text x="{x:.1f}" y="22" class="meta">{label}</text>')

day_labels = "".join(
    f'<text x="14" y="{pad_top + r * (cell + gap) + 10}" class="meta">{lbl}</text>'
    for r, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
)

legend_y = height - 22
legend_x = width - 190
legend = [f'<text x="{legend_x - 32}" y="{legend_y + 10}" class="meta">Less</text>']
for i, color in enumerate(PALETTE):
    legend.append(
        f'<rect x="{legend_x + i * 16}" y="{legend_y}" width="12" height="12" rx="2" fill="{color}" />'
    )
legend.append(f'<text x="{legend_x + len(PALETTE) * 16 + 6}" y="{legend_y + 10}" class="meta">More</text>')

best = data["best_day"]["count"]
footer = (
    f'<text x="{start_x}" y="{legend_y + 10}" class="meta">'
    f'{data["total"]:,} contributions · streak {data["current_streak"]}d '
    f'(best {data["longest_streak"]}d) · peak day {best}</text>'
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    .bg {{ fill: #050505; }}
    .meta {{ fill: #6e7681; font: 10.5px ui-monospace, monospace; }}
    .box {{ opacity: 0; animation: dropIn 0.25s ease forwards; }}
    @keyframes dropIn {{
      from {{ opacity: 0; transform: translateY(-4px); }}
      to   {{ opacity: 1; transform: translateY(0); }}
    }}
  </style>
  <rect width="100%" height="100%" rx="6" class="bg" />
  {''.join(month_labels)}
  {day_labels}
  {''.join(rects)}
  {footer}
  {''.join(legend)}
</svg>"""

with open("contrib-heatmap.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("Wrote contrib-heatmap.svg")
