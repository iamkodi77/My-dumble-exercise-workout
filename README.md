# One Dumbbell, Big Arms

An illustrated 12-week biceps / triceps / shoulder plan built around **one loadable
dumbbell with 5 lb plates** — for a 35-year-old lifter at ~82 kg, 175 cm.

## The plan

Open **[`arm-builder.html`](arm-builder.html)** — a single self-contained page (no internet
needed). Everything is in it:

- a muscle map of the arm and what each session emphasises
- how to load the dumbbell (plate maths + a progression rule)
- your training week, the 3 sessions, rest and effort targets
- **10 exercises, each with two hand-drawn SVG posture diagrams** (start / finish),
  the worked muscle marked in orange, the dumbbell path in a blue dashed arrow
- form cues, common mistakes, a printable cheat sheet, nutrition targets and safety rules

## Files

| File | What it is |
| --- | --- |
| `arm-builder.html` | The guide. Open it in a browser or print it. |
| `tools/figure_lib.py` | Small SVG mannequin library (bodies, limbs, dumbbells, labels) |
| `tools/bases.py` | Reusable poses: front, side, seated, hinged |
| `tools/exercises.py` | The 10 exercise diagrams |
| `tools/build.py` | Assembles `arm-builder.html` |

## Rebuild the page

```bash
python3 tools/build.py     # writes arm-builder.html
```

Figures are plain Python-generated SVG, so you can tweak a pose in `tools/bases.py`
and rebuild without any image assets.
