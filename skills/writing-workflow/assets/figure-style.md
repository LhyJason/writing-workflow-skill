# Figure style (图表样式): <document title>

Every figure in the document takes its colours from this file: result plots, PPT schematics and
flowcharts alike. When a colour changes, change it here first, then in the plotting scripts and
the PPT.

**Palette chosen for this document:** <A / B / C / the user's own> (chosen by the user on <date>)

## Choosing a palette

The skill bundles three palettes, drawn from published figures and checked for contrast on white
and under colour-blindness simulation. They differ in their categorical colours (the colours that
tell groups apart); the highlight, sequential, diverging and schematic colours further down go
with all three.

| Palette | Look | Best for | Categories |
|---|---|---|---|
| **A, pink and blue** (default) | soft, light fills with darker lines of the same hue | figures that mix bars, violins or boxes with lines; up to four groups | 4 + grey |
| **B, NPG** | saturated, journal-standard (the Nature Publishing Group palette in ggsci) | five groups; one colour per group that works as both fill and line | 5 + grey |
| **C, high contrast** (teal, orange, red) | strong, dark | two or three series that must be told apart at a glance (overlapping lines, print); ordered series such as a parameter sweep | 3, or 6 ordered |

How to recommend one (the agent recommends, the user chooses):

1. Look at the figures the document needs, or ask: how many groups the busiest figure has,
   whether the groups are ordered (low to high) or not, and whether the figures are mostly filled
   areas or mostly lines.
2. Recommend:
   - up to four unordered groups → **A**;
   - five unordered groups, or figures that need one colour per group for both fills and lines → **B**;
   - two or three series drawn as lines that overlap, or groups that are ordered → **C**;
   - more than five groups → none fits; suggest splitting the figure or merging groups, and ask.
3. Show the user the candidate palettes with one line on why, and wait for the choice. Write the
   choice at the top of this file. If the user has colours of their own, replace the palette
   tables with them instead.

One document uses one palette. Do not switch palettes between figures.

## Concept colours

One row per concept that appears in more than one figure, so that it has the same colour
everywhere. Take the colours from the chosen palette's slots. The user decides which concept gets
which slot.

| Concept | Slot | Fill | Line / point | Used in |
|---|---|---|---|---|
| <for example: our method> | 1 | | | |
| | | | | |

## Palette A: pink and blue (default)

Each slot has a light colour for filled areas and a dark colour of the same hue for lines and
points.

| Slot | Fill (bars, violins, boxes, areas) | Line / point (lines, markers, error bars) | Hue |
|---|---|---|---|
| 1 | `#8AB2D1` | `#337BAC` | blue |
| 2 | `#EBB3CF` | `#DF81A5` | pink |
| 3 | `#F3E19C` | `#F09B00` | yellow / orange |
| 4 | `#A9D9BB` | `#005F73` | green / deep teal |
| Other, baseline | `#D5D1D1` | `#808080` | grey |

Notes: the blue and pink fills are a weak pair under protanopia, so a two-group comparison in
these fills gets direct labels. Grey sits close to pink for colour-blind readers: draw a grey line
dashed and hatch a grey fill. The orange line is the lightest line colour; draw it a little
thicker.

## Palette B: NPG

One colour per slot, dark enough for both fills and lines.

| Slot | Colour | Hue |
|---|---|---|
| 1 | `#E64B35` | red |
| 2 | `#4DBBD5` | sky blue |
| 3 | `#3C5488` | navy |
| 4 | `#F39B7F` | salmon |
| 5 | `#8491B4` | grey blue |
| Other, baseline | `#808080` | grey |

Notes: these are five of the ten colours of ggsci's `pal_npg()`, at their standard values; the
five are the ones seen together in the published figure this palette was taken from. The weakest pair under
deuteranopia is sky blue and grey blue (slots 2 and 5); avoid putting them next to each other.
For a lighter fill of a slot, use the same colour at about 60% opacity rather than a new colour.

## Palette C: high contrast (teal, orange, red)

| Use | Colours |
|---|---|
| Up to three groups | `#016171` teal · `#F09B00` orange · `#AE2012` red |
| Ordered series (low to high), up to six | `#005F73` → `#0A9396` → `#EE9B00` → `#CA6702` → `#BE450D` → `#9C2327` |
| Other, baseline | `#808080` grey |

Notes: the three-group set is the most distinct of all the bundled colours, also under
colour-blindness simulation. In the ordered set the two oranges (`#CA6702`, `#BE450D`) are the
closest pair; with fewer than six series, drop one of them first. For fills, use the same colours
at about 60% opacity.

## Highlight (all palettes)

For a figure whose point is one item against the rest.

| Role | Colour |
|---|---|
| The item | `#E9687A` |
| Everything else | `#D5D1D1` |
| Light background behind the item | `#F6DFD6` |

## Sequential, low to high (all palettes)

`#D5E8F1` → `#B1D7F2` → `#90B4CF` → `#5293C9` → `#337BAC`

For a continuous colour bar, interpolate between the two ends (`#D5E8F1`, `#337BAC`) rather than
using the five steps, whose spacing is uneven.

## Diverging, around a midpoint (all palettes)

`#5293C9` `#97CEFF` `#B2D0E8` · `#FFFFFF` (midpoint) · `#ECADC4` `#E797B4` `#DF81A5`

The seven steps are for binned classes. For a continuous colour bar, interpolate through the two
ends and white (`#5293C9`, `#FFFFFF`, `#DF81A5`): `#97CEFF` is more saturated than its
neighbours and shows as a bright band when all seven are interpolated.

Put the midpoint (zero, the baseline, no change) at white. Which end is "below" and which is
"above" is stated in the colour bar label.

## Schematics and flowcharts, PPT (all palettes)

| Role | Colour |
|---|---|
| Page or panel background | `#FDF5F1` |
| Regions, ordinary boxes | `#BBD1E7` |
| Key boxes, arrows | `#6D8BC3` |
| The opposing side (for example the adversary) | `#E9B6BE` |
| Small accents | `#F3E19C` |

Text on a coloured box uses a dark colour of the same hue, not black. Where a concept in the
concept table appears in a schematic, it keeps its concept colour, whichever palette that comes
from.

## Rules

- **Stay within the chosen palette's number of categories** (A: four plus grey; B: five plus
  grey; C: three, or six ordered). With more, ask the user: split the figure or merge groups.
- **Light colours are for fills only.** Palette A's fill colours and the light end of the
  sequential scale are too pale on white (contrast below 3:1) for lines, small markers or text.
- **Grey means "other" or "baseline" only.** Draw a grey line dashed and hatch a grey fill.
- **Never let colour carry the information alone.** Label lines and bars directly where there is
  room, and give lines different styles or markers.
- **Do not use blue and purple as two categories** in the same figure; they merge under
  deuteranopia.
- **Check a figure in greyscale** before handing it over: anything that only colour separates
  needs a label, a line style or a marker.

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

Copy `figure-style.mplstyle` next to the plotting scripts. It sets the font, sizes, export
settings and the line colour cycle. The cycle is palette A's; for B or C, switch the
`axes.prop_cycle` line as the comments in the file show. Fill colours, the highlight colours and
the colour maps are set in the script:

```python
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

plt.style.use("figure-style.mplstyle")

# Palette A; for B or C, replace these with the chosen palette's slots.
FILL = ["#8AB2D1", "#EBB3CF", "#F3E19C", "#A9D9BB", "#D5D1D1"]
LINE = ["#337BAC", "#DF81A5", "#F09B00", "#005F73", "#808080"]
SEQ = LinearSegmentedColormap.from_list("seq", ["#D5E8F1", "#337BAC"])
DIV = LinearSegmentedColormap.from_list("div", ["#5293C9", "#FFFFFF", "#DF81A5"])
```

For a diverging map, centre it on the midpoint with `matplotlib.colors.TwoSlopeNorm(vcenter=...)`.
