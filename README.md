[![make.fun competition](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/Fawulana/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e-entry/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/Fawulana/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e-entry/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

# Night Shift Operator — Retro-Futuristic Mission Patch

One original high-contrast mission patch for an autonomous night-shift AI
operator: a geometric robot-owl sentinel with circuit-trace brow feathers,
two huge orange lamp eyes, antennae, stars, and a burnt-orange crescent
moon cradling it from below, inside a cream stitched circular border.
"NIGHT SHIFT" arcs over the top in bold cream block letters and
"OPERATOR" closes the bottom in orange. The palette is deliberately
limited — deep navy, warm cream, burnt orange, and teal — in a flat
mid-century screen-print / space-agency emblem style, so the emblem stays
readable at the size of a patch on a sleeve.

The artwork (`asset.png`, 1024×1024) was generated with an image model
for this entry and stored in the repository; `main.py` copies it
byte-for-byte to the output image, so every run is deterministic and
offline.

## Run

```sh
python3 main.py
```

This writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` if that variable is set,
otherwise to `/output` (creating the directory if needed). Python 3
standard library only; no network, no dependencies.

To write somewhere else for a local check:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/patch-out python3 main.py
```

## Files

- `main.py` — entrypoint; copies the artwork to `entry.png`.
- `asset.png` — the mission-patch artwork (1024×1024 PNG, under 1 MiB).
- `LICENSE` — MIT.
