from html import escape
from PIL import Image

INPUT = "source-prepped.png"
OUTPUT = "aditya-ascii.svg"
RAMP = " .`:-=+*cs#%@"
COLS, ROWS = 100, 53

img = Image.open(INPUT).convert("L").resize((COLS, ROWS))
pixels = list(img.getdata())

lines = []
for r in range(ROWS):
    row = pixels[r * COLS : (r + 1) * COLS]
    chars = [RAMP[int((255 - p) / 255 * (len(RAMP) - 1))] for p in row]
    lines.append("".join(chars))

char_w, line_h, pad = 3.5, 6.8, 10
width = int(COLS * char_w + pad * 2)
height = int(ROWS * line_h + pad * 2)
row_dur, stagger = 0.08, 0.04

defs, body = [], []
for i, line in enumerate(lines):
    y = pad + (i + 1) * line_h
    begin = round(i * stagger, 3)
    full_w = COLS * char_w

    defs.append(
        f'<clipPath id="c{i}">'
        f'<rect x="{pad}" y="{y - line_h}" width="0" height="{line_h + 2}">'
        f'<animate attributeName="width" from="0" to="{full_w:.1f}" '
        f'begin="{begin}s" dur="{row_dur}s" fill="freeze" />'
        f'</rect></clipPath>'
    )
    body.append(
        f'<text x="{pad}" y="{y:.1f}" clip-path="url(#c{i})" class="ascii">'
        f'{escape(line)}</text>'
    )
    body.append(
        f'<rect x="{pad}" y="{y - line_h + 1:.1f}" width="3.5" height="{line_h - 1:.1f}" '
        f'fill="#e6edf3" opacity="0">'
        f'<set attributeName="opacity" to="1" begin="{begin}s" dur="{row_dur}s" />'
        f'<animate attributeName="x" from="{pad}" to="{pad + full_w:.1f}" '
        f'begin="{begin}s" dur="{row_dur}s" fill="freeze" />'
        f'</rect>'
    )

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    .bg {{ fill: #050505; }}
    .ascii {{
      fill: #d0d7de;
      font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, monospace;
      font-size: 5.8px;
      white-space: pre;
    }}
  </style>
  <defs>{''.join(defs)}</defs>
  <rect width="100%" height="100%" rx="6" class="bg" />
  {''.join(body)}
</svg>"""

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(svg)
print(f"Wrote {OUTPUT}")
