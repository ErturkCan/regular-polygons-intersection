# Intersections of regular polygons

How many distinct crossing points can overlapping regular polygons produce? This repository contains my [paper](paper.pdf), figures and a Python script that checks a set of configurations numerically.

The project placed 3rd in Mathematics & Computer Science at MOSTRATEC (Novo Hamburgo, Brazil, September 2024), among 200 finalist projects from 23 countries.

<img src="figures/demo.svg" width="440" alt="Three regular pentagons with 30 computed crossing points" />

This example uses `regular_polygon` (rotations 0, 0.31 and 0.68 radians) and `crossing_points` from `verify.py`. Run `python demo.py` to regenerate the diagram and its coordinates in `figures/demo.json`. It illustrates one checked configuration.

## Run the checks

Intersection counts use the Python standard library. Install Shapely for bounded-region counts as well:

```bash
pip install -r requirements.txt
python verify.py
```

The script checks:

- Two equal regular k-gons over a range of rotations, looking for `2k` crossings.
- Rotated configurations of 2–5 equal polygons with 3–6 sides, comparing the count with `k * n * (n - 1)`.
- Six mixed configurations containing a triangle and two or three larger polygons.

For connected arrangements with distinct transverse crossings, the bounded-region count is `P + 1`. General position alone does not guarantee the maximum number of crossings. The numerical checks cover the configurations constructed in the script; they are not an exhaustive search or a replacement for a proof.

`verify.py` prints predicted and computed counts, reports when region checks are skipped, and returns a nonzero exit status if a check fails. Coordinates use floating-point arithmetic and crossing points are deduplicated with a tolerance.

## Contents

- [paper.pdf](paper.pdf): the written argument.
- [verify.py](verify.py): segment intersections, point deduplication and optional region counting.
- [figures/](figures/): diagrams used to explain the geometry.

## License

See [LICENSE](LICENSE).
