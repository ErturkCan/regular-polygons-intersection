"""Export an example using the same geometry functions as verify.py."""

import json
from pathlib import Path

from verify import crossing_points, regular_polygon


def main():
    polygons = [regular_polygon(5, rotation=a) for a in (0, 0.31, 0.68)]
    points = crossing_points(polygons)
    assert len(points) == 30, f"Expected 30 crossings, got {len(points)}"
    output = Path(__file__).parent / "figures"
    output.mkdir(exist_ok=True)
    example = {"sides": 5, "polygons": polygons, "crossings": points,
               "count": len(points), "configuration": "regular_polygon(5), rotations 0, 0.31, 0.68 radians"}
    (output / "demo.json").write_text(json.dumps(example, indent=2) + "\n")
    def project(p):
        return 280 + 200 * p[0], 260 - 200 * p[1]
    shapes = []
    for polygon, color in zip(polygons, ("#556B43", "#2E4A63", "#6E4B3F")):
        coords = " ".join(f"{x:.3f},{y:.3f}" for x, y in map(project, polygon))
        shapes.append(f'<polygon points="{coords}" fill="none" stroke="{color}" stroke-width="2"/>')
    for point in points:
        x, y = project(point)
        shapes.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="3.5" fill="#18181B" stroke="#FCFCFB"/>')
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 540" '
           'role="img" aria-label="Three regular pentagons with 30 computed crossings">'
           '<rect width="560" height="540" rx="20" fill="#FCFCFB"/>'
           + ''.join(shapes) + '<text x="28" y="514" fill="#556B43" '
           'font-family="sans-serif" font-size="18">3 pentagons · 30 computed crossings</text></svg>')
    (output / "demo.svg").write_text(svg + "\n")
    print(f"Saved demo.svg and demo.json: {len(points)} computed crossings")


if __name__ == "__main__":
    main()
