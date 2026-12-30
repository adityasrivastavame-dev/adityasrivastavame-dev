"""Build the profile's long exposure from the same daily data as the calendar."""
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKY = ROOT / "assets"
CX, CY = 682, 106


def trails(days):
    # Use the date as a seed for each trail. Its position
    # stays fixed when the calendar rolls forward, even across a new year.
    result = []
    for day in days:
        count = int(day["count"])
        if not count:
            continue
        rng = random.Random(day["date"])
        r = rng.uniform(27, 247)
        sweep = 8 + 114 * count / (count + 9)
        # Find a section that stays inside the sky and clear of the lettering.
        for _ in range(100):
            angle = rng.uniform(-180, 180)
            def point(fraction):
                a = math.radians(angle + sweep * fraction)
                return CX + r * math.cos(a), CY + r * math.sin(a)
            if all(444 < x < 951 and 6 < y < (150 if x > 880 else 190 if x > 730 else 207)
                   for x, y in (point(f/6) for f in range(7))):
                break
        else:
            r = rng.uniform(34, 77)
        x, y = point(0)
        end_x, end_y = point(1)
        color = rng.choice(["#d5e6ff", "#fff4d8", "#abcfff", "#e7f2ff"])
        alpha = min(.91, .45 + .035 * count + rng.random() * .22)
        result.append(
            f'<g opacity="{alpha:.2f}" style="color:{color}">'
            f'<title>{day["date"]} · {count}</title>'
            f'<path pathLength="1" d="M{x:.1f} {y:.1f}A{r:.1f} {r:.1f} 0 0 1 {end_x:.1f} {end_y:.1f}"/>'
            f'<circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="1.1"/></g>'
        )
    return "\n".join(result)


if __name__ == "__main__":
    data = json.loads((ROOT / "data/contributions.json").read_text())
    template = (SKY / "exposure.template.svg").read_text()
    svg = template.replace("<!-- trails -->", trails(data["days"]))
    (SKY / "exposure.svg").write_text(svg, encoding="utf-8")
