# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/rayarvan77/loaf-achieved-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/rayarvan77/loaf-achieved-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Entry for the [make.fun](https://make.fun) bounty
[Loaf Achieved](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7).

## The picture

A tiny kitchen robot has clearly lost a fight with a bag of flour —
and won the war. Apron and face dusted white, one glowing amber eye
squinting with pride, the other squeezed shut, it hoists a
hilariously lopsided sourdough on a tilted board. The loaf's heavy
end sags over the edge like it might slide off at any second, crumbs
already falling. Steam curls up. The kitchen stays warm and spare:
one arched window, one shelf of jars, the defeated flour sack.

Concept-first, in the order the judge reads it:

- **Charm first** — the hopeful face is the centre: one big glowing
  eye, rosy cheeks, a small proud smile.
- **Comedy second** — the drooping loaf, the tilted board, flour in
  the air and on everything.
- **Clarity always** — a few large shapes that read at thumbnail
  size; no text, no clutter.

## How it runs

`main.py` is a deterministic procedural illustration in pure Python
3.13 standard library: a tiny rasteriser (ellipses, rounded
rectangles, polygons, capsules, arcs) paints the scene into a
1024×1024 buffer and encodes `/output/entry.png` with `zlib` and
`struct`. The flour dusting uses a fixed seed, so every run writes
the identical PNG (about 45 KB, well under the 1 MiB gate).

```sh
python3 main.py   # writes /output/entry.png
```
