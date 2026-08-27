# Graphics

Six bitplanes, 64 colours, **24-bit palettes**, and no copper list to
disassemble — the game writes the hardware itself, so the geometry has to
come out of the arithmetic and then be confirmed by looking.

## The palette test, applied

Each level's `PAL` chunk carries 64 entries of **three bytes each**, RGB.
The question the platform notes insist on is whether that is real 24-bit
colour or a 4-bit value written into a byte — and they insist on their
*corrected* form of the test, which accepts both ways of writing a 4-bit
value into a byte (`0xF` as `0xFF` **and** `0xF` as `0xF0`):

```python
def needs_more_than_4_bits(b):
    return (b & 0x0F) != 0 and (b >> 4) != (b & 0x0F)
```

```
1648 of 3072 palette bytes need more than 4 bits  (53.6 %)
```

and it is not concentrated anywhere: every one of the sixteen levels scores
between 82 and 116 of its 192 palette bytes. If these were 12-bit values
expanded into bytes the count would be zero. **The palettes are genuinely
24-bit**, on every level, and the executable
[writes them through BPLCON3's LOCT bit](06-executables.md) exactly as AGA
requires. This is the second disc in the series to use AGA's colour depth, after
*Prey*'s CD32 release — and unlike *Prey*, which uses it on 6 of 14 screens,
this one uses it in **every level**.

Entry 0 is `FF 00 FF`, magenta, the transparency key.

Eleven distinct palettes across sixteen levels; CowTree, Makiah and the
interior of Sharma share one, and each of Outlaws, Sandoon and Spiral shares
its palette between its outdoor and indoor file.

## Tiles

16 × 16 pixels, six planes, **interleaved by row**: for each of the sixteen
rows, six 16-bit words, one per plane. 192 bytes per tile. The
[`BGFX` arithmetic](07-level-format.md) predicts the chunk length exactly on
all sixteen levels, and then this comes out of it:

![CowTree Island tile bank](img/cowtree-tiles.png)

560 tiles, and they are immediately legible — grass, water, stone, wooden
walkways, a `SHOP` sign, lettering for `Cow Tree Island`, a character
portrait. The magenta band at the bottom is the transparency key showing
through the unused tail of the last row.

### The three property planes

Each tile also carries **three 32-byte bitmaps** and **four bytes of
attributes**. Thirty-two bytes is one bit per pixel over 16 × 16, and the
obvious guess — that they are transparency masks — is wrong: plane 0 agrees
with "this pixel is not colour 0" only 35.7 % of the time, which is no
agreement at all. They are independent **property planes**, and looking at
them says what kind:

![Tiles and their three property planes](img/tile-masks.png)

*Top left, the tiles; then planes 0, 1 and 2.*

Plane 0 is set over the roofs, walls, stone and water and clear over the
grass — a blocking map. Planes 1 and 2 are progressively sparser (39.9 %,
22.7 % and 13.0 % of bits set across the level's 560 tiles) and mark much
smaller sets of pixels. Most cells are wholly set or wholly clear, so the
information is usually per *tile* — but not always, and the exceptions are
the point: diagonal edges and curved shorelines appear in the planes at
pixel resolution. That is why they are stored per pixel and why there are
three of them rather than three bits in the attribute word.

The four attribute bytes per tile take only **18 distinct values** across
560 tiles, and the top bit of the first byte carries most of the variation.

## The maps

The `MAP` chunk is a plain grid of 16-bit tile indices, so with the tile bank
decoded the whole level draws:

![CowTree Island](img/cowtree-map.png)

That is 140 × 112 tiles — 2,240 × 1,792 pixels — of Cow Tree Island: houses,
the walled garden, the bridges, the beach along the south edge. And the
largest map in the game, Gilliards Rhine at 200 × 160 tiles:

![Gilliards Rhine](img/gilliards-map.png)

Interiors are separate files and much narrower, but built the same way:

![Sharma, interiors](img/sharma-inside-map.png)

All sixteen render with `tools/render.py`.

## Objects

`OGFX` records are a 12-byte header — width, height, flags, and the offset of
the mask — then pixels, then a mask of the same size, both six planes
interleaved. Widths and heights are arbitrary rather than fixed; on CowTree
Island the first frames are 32 × 28.

![CowTree Island object frames](img/cowtree-objects.png)

266 frames on this level: Cho in every facing with and without each weapon,
the villagers, the enemies, explosions, collectables, and the bubbles and
sparkles. Rendered against the magenta key with the mask applied — the mask
is stored six planes deep even though it carries one bit of information,
which is a blitter convenience rather than a format requirement.

Outdoor levels carry between 213 and 300 frames each. **Indoor levels carry
none** — their `OGFX` chunk is ten bytes, a header with a zero count.

## What is not here

No ILBM anywhere on the disc. No CDXL, no animation format, no copper lists
in the level data. `speris-logos` — 378 KB, one hunk, **zero library calls**
— presumably holds the title artwork in yet another arrangement, and is the
one part of the graphics that this pass did not open. See
[13-open-questions.md](13-open-questions.md).

## Reproducing this

```
python tools/render.py _work/unpacked/Levels/Outside/CowTree.Lev
python tools/ogfx.py   _work/unpacked/Levels/Outside/CowTree.Lev
```

Both write into `_work/`. Note that the shipped filenames are
[not consistently capitalised](03-filesystem.md), so a `*.Lev` glob quietly
misses `gilliards.lev`.
