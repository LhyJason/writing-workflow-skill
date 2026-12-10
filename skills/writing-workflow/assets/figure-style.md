# Figure style (图表样式): <document title>

Every figure in the document takes its colours from this file: result plots, PPT schematics and
flowcharts alike. When a colour changes, change it here first, then in the plotting scripts and
the PPT.

The values below are the default palette (palette A, pink and blue). Keep them, or replace them
with the user's own before the first figure is drawn.

## Concept colours

One row per concept that appears in more than one figure, so that it has the same colour
everywhere. Take the colours from the slots below. The user decides which concept gets which
slot.

| Concept | Slot | Fill | Line / point | Used in |
|---|---|---|---|---|
| <for example: our method> | 1 | `#8AB2D1` | `#337BAC` | |
| | | | | |

## Categorical colours

Each slot has a light colour for filled areas and a dark colour of the same hue for lines and
points.

| Slot | Fill (bars, violins, boxes, areas) | Line / point (lines, markers, error bars) | Hue |
|---|---|---|---|
| 1 | `#8AB2D1` | `#337BAC` | blue |
| 2 | `#EBB3CF` | `#DF81A5` | pink |
| 3 | `#F3E19C` | `#F09B00` | yellow / orange |
| 4 | `#A9D9BB` | `#005F73` | green / deep teal |
| Other, baseline | `#D5D1D1` | `#808080` | grey |

## Highlight

For a figure whose point is one item against the rest.

| Role | Colour |
|---|---|
| The item | `#E9687A` |
| Everything else | `#D5D1D1` |
| Light background behind the item | `#F6DFD6` |

## Sequential (low to high)

`#D5E8F1` → `#B1D7F2` → `#90B4CF` → `#5293C9` → `#337BAC`

For a continuous colour bar, interpolate between the two ends (`#D5E8F1`, `#337BAC`) rather than
using the five steps, whose spacing is uneven.

## Diverging (around a midpoint)

`#5293C9` `#97CEFF` `#B2D0E8` · `#FFFFFF` (midpoint) · `#ECADC4` `#E797B4` `#DF81A5`

The seven steps are for binned classes. For a continuous colour bar, interpolate through the two
ends and white (`#5293C9`, `#FFFFFF`, `#DF81A5`): `#97CEFF` is more saturated than its
neighbours and shows as a bright band when all seven are interpolated.

Put the midpoint (zero, the baseline, no change) at white. Which end is "below" and which is
"above" is stated in the colour bar label.

## Schematics and flowcharts (PPT)

| Role | Colour |
|---|---|
| Page or panel background | `#FDF5F1` |
| Regions, ordinary boxes | `#BBD1E7` |
| Key boxes, arrows | `#6D8BC3` |
| The opposing side (for example the adversary) | `#E9B6BE` |
| Small accents | `#F3E19C` |

Text on a coloured box uses a dark colour of the same hue, not black. Where a concept in the
concept table appears in a schematic, it keeps its concept colour.

## Rules

- **At most four categories plus grey** in one figure. With more, ask the user: split the figure,
  or switch to palette B below.
- **Light colours are for fills only.** The fill colours and the light end of the sequential
  scale are too pale on white (contrast below 3:1) for lines, small markers or text.
- **Grey means "other" or "baseline" only.** Draw a grey line dashed, and give a grey fill a
  hatch where it sits next to pink: the two are hard to tell apart for colour-blind readers.
- **Never let colour carry the information alone.** Label lines and bars directly where there is
  room, and give lines different styles or markers. A two-group comparison of blue and pink fills
  gets direct labels, because that pair is weak under protanopia.
- **Do not use blue and purple as two categories** in the same figure; they merge under
  deuteranopia.
- **Draw the orange line (`#F09B00`) a little thicker** than the others; it is the lightest of the
  line colours.
- **Check a figure in greyscale** before handing it over: anything that only colour separates
  needs a label, a line style or a marker.

## Alternative palettes (only when the user agrees)

- **Palette B, more categories (NPG):** `#E64B35` `#4DBBD5` `#3C5488` `#F39B7F` `#8491B4`, grey
  `#808080`. Dark enough for both fills and lines.
- **Palette C, strong contrast:** three categories `#F09B00` `#016171` `#AE2012`; six ordered
  lines `#005F73` `#0A9396` `#EE9B00` `#CA6702` `#BE450D` `#9C2327`.

## Text and size

Defaults in [figure-style.mplstyle](figure-style.mplstyle); adjust them to the venue's
author guidelines and record the change here.

| Item | Value |
|---|---|
| Font | Arial (fallback Helvetica, DejaVu Sans) |
| Font size | 8 pt (tick labels 7 pt) |
| Single-column width | 3.5 in (about 89 mm) |
| Line width | 1.5 pt |
| Export | vector PDF, fonts embedded as text (Type 42); 300 dpi for raster |

## matplotlib

Copy `figure-style.mplstyle` next to the plotting scripts. It sets the line colours (slots 1–4,
then grey), font, sizes and export settings. Fill colours, the highlight colours and the colour
maps are set in the script:

```python
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

plt.style.use("figure-style.mplstyle")

FILL = ["#8AB2D1", "#EBB3CF", "#F3E19C", "#A9D9BB", "#D5D1D1"]
LINE = ["#337BAC", "#DF81A5", "#F09B00", "#005F73", "#808080"]
SEQ = LinearSegmentedColormap.from_list("seq", ["#D5E8F1", "#337BAC"])
DIV = LinearSegmentedColormap.from_list("div", ["#5293C9", "#FFFFFF", "#DF81A5"])
```

For a diverging map, centre it on the midpoint with `matplotlib.colors.TwoSlopeNorm(vcenter=...)`.
