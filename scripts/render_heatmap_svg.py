import json
from datetime import datetime

with open("data/contributions.json", encoding="utf-8") as f:
    data = json.load(f)

days = data["days"]
palette = ["#202C38", "#214452", "#2B6877", "#4296A7", "#79D8E6"]
width, height = 860, 178
cell, step = 11, 14
start_x, start_y = 63, 35
rects, month_labels = [], []
last_month = None
last_label_x = -100
first_month_days = sum(day["date"][:7] == days[0]["date"][:7] for day in days[:31]) if days else 0

for idx, day in enumerate(days):
    col, row = divmod(idx, 7)
    x, y = start_x + col * step, start_y + row * step
    level = max(0, min(int(day["level"]), 4))
    rects.append(
        f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{palette[level]}"/>'
    )
    month = day["date"][:7]
    if month != last_month:
        if (idx != 0 or first_month_days >= 21) and x - last_label_x >= 38:
            label = datetime.strptime(month, "%Y-%m").strftime("%b")
            month_labels.append(f'<text x="{x}" y="22" class="meta">{label}</text>')
            last_label_x = x
        last_month = month

day_labels = "".join(
    f'<text x="24" y="{start_y + row * step + 9}" class="meta">{label}</text>'
    for row, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]
)

legend_x, legend_y = 720, 147
legend = [f'<text x="{legend_x - 34}" y="{legend_y + 9}" class="meta">Less</text>']
for index, color in enumerate(palette):
    legend.append(
        f'<rect x="{legend_x + index * 14}" y="{legend_y}" width="11" height="11" rx="2" fill="{color}"/>'
    )
legend.append(f'<text x="{legend_x + 76}" y="{legend_y + 9}" class="meta">More</text>')

footer = (
    f'<text x="24" y="157" class="meta">'
    f'{data["total"]:,} contributions · {data["current_streak"]}d current streak '
    f'· {data["longest_streak"]}d longest streak</text>'
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>.meta {{ fill: #A7B9C9; font: 11px ui-monospace, Consolas, monospace; }}</style>
  <rect x=".5" y=".5" width="859" height="177" rx="12" fill="#0C141E" stroke="#344653"/>
  {''.join(month_labels)}
  {day_labels}
  {''.join(rects)}
  <path d="M24 135H836" stroke="#344653"/>
  {footer}
  {''.join(legend)}
</svg>"""

with open("contrib-heatmap.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("Wrote contrib-heatmap.svg")
