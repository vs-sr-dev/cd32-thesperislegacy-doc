# `LEV2` — the level container

Every one of the sixteen levels is, once decrunched, the same thing: a small
header, a 40-byte name, and **seven tagged chunks**.

```
0x00  'LEV2'
0x04  ULONG   offset of the first chunk (always 0x54)
0x08  ULONG   total length of the file
0x0C  ULONG x 7   offsets of the seven chunks
0x28  UWORD x 2   both always 1
0x2C  40 bytes    name, space-padded
0x54  the chunks
```

The chunk count is not stored: the engine reads exactly seven offsets because
it knows there are seven. Each chunk then repeats the pattern

```
0x00  four-byte tag
0x04  ULONG  length of the chunk, including this header
0x08  UWORD  count
0x0A  ULONG x count   offsets of the records, from the start of the chunk
```

so the first record always begins at `10 + count*4`, which is a free
consistency check and one that holds on every chunk of every level.

| Tag | What |
|---|---|
| `PAL` | palettes |
| `MAP` | the tile grid |
| `BGFX` | the tile bank, plus masks and per-tile attributes |
| `BANI` | background animations |
| `OATS` | object attributes — **and their names** |
| `OPOS` | object placements |
| `OGFX` | object graphics |

## The sixteen levels

| Level | Map | Tiles | Objects | Frames | Total |
|---|---|--:|--:|--:|--:|
| `gilliards.lev` | 200×160 | 640 | 106 | 260 | 527,420 |
| `Spiral.Lev` | 80×160 | 451 | 88 | 300 | 489,338 |
| `CowTree.Lev` | 140×112 | 560 | 68 | 266 | 440,688 |
| `Makiah.Lev` | 100×112 | 560 | 35 | 213 | 392,536 |
| `Sharma.Lev` | 100×64 | 520 | 18 | 252 | 379,290 |
| `Tunnel.Lev` | 100×80 | 370 | 39 | 265 | 367,290 |
| `Sandoon.Lev` | 100×80 | 120 | 48 | 222 | 330,728 |
| `Outlaws.Lev` | 80×48 | 350 | 28 | 250 | 318,448 |
| `Sharma-2.Lev` | 80×130 | 352 | 42 | 0 | 140,844 |
| `Gilliards-2.Lev` | 60×46 | 298 | 26 | 0 | 107,996 |
| `CowTree-2.Lev` | 40×103 | 294 | 19 | 0 | 107,364 |
| `Outlaws-2.Lev` | 80×78 | 266 | 23 | 0 | 102,378 |
| `Makiah-2.Lev` | 60×46 | 300 | 4 | 0 | 101,548 |
| `Spiral-2.Lev` | 60×42 | 180 | 24 | 0 | 70,628 |
| `Tunnel-2.Lev` | 40×45 | 83 | 8 | 0 | 36,988 |
| `Sandoon-2.Lev` | 40×56 | 59 | 22 | 0 | 33,032 |

The largest map, Gilliards Rhine, is 200 × 160 tiles = **3,200 × 2,560
pixels**. Every indoor level has an `OGFX` chunk of exactly **10 bytes** — a
header and no records at all. Indoor object graphics come from somewhere
else; the objects themselves are placed and named as usual.

## `MAP`

```
0x0A  UWORD  width in tiles
0x0C  UWORD  0
0x0E  UWORD  height in tiles
0x10  UWORD x width*height   tile indices, row-major
```

`16 + width*height*2` equals the chunk length on all sixteen levels, which is
how the field order was pinned down without guessing.

## `BGFX`

```
0x0A  ULONG  offset of the attribute table
0x0E  ULONG  offset of mask plane 0
0x12  ULONG  offset of mask plane 1
0x16  ULONG  offset of mask plane 2
0x1A  N x 192 bytes   the tiles
      N x 32          mask 0
      N x 32          mask 1
      N x 32          mask 2
      N x 4           attributes
```

192 bytes per tile is 16 × 16 pixels in **six bitplanes, interleaved by row**
— six 16-bit words per pixel row, one per plane, the Amiga's usual
arrangement. The arithmetic

```
26 + N*192 + 3*(N*32) + N*4  ==  chunk length
```

holds exactly on all sixteen levels, which settles the geometry before
anything is rendered. And then it renders — see [08-graphics.md](08-graphics.md).

## `OATS`, `OPOS`, `OGFX`

`OATS` records are variable length and open with a **21-byte name**:
`Mad cow`, `Seeking Crabs`, `Bar-Tender`, `poo guard`, `Player weapon anims`.
Seven slot indices hold the same thing in every level — 7 bullets, 8
explosions, 10/11/12 the player's animation sets, 20 collectables, 21
interactive objects — so those are hard-coded in the engine. The full list is
[notes/object-inventory.md](../notes/object-inventory.md).

`OPOS` records are a fixed **196 bytes**, one per placed object.

`OGFX` records are a 12-byte header — width, height, flags, and the offset of
the mask — followed by the pixels and then a mask of the same size, both six
planes interleaved like the tiles.

## The name field, and what it says

```
'   Egyptian World    Tuten Carmens Tomb '
```

That is the name in **all sixteen levels**. Not one of them was ever renamed.
There is no Egyptian world in The Speris Legacy and no character called
Tuten Carmen; this is the editor's template level, and the field was
apparently never wired up to anything the player could see, so it never got
noticed. See [12-leftovers.md](12-leftovers.md).

## And one level has a corrupted tag

`Makiah-2.Lev`'s third chunk is tagged

```
42 47 00 65     "BG\0e"
```

instead of `42 47 46 58`, `BGFX`. Two bytes wrong, in the shipped master.
Everything else about the file is intact — the chunk length is right, the
record offsets are right, the tiles decode — because **the engine never
validates chunk tags**. It checks `LEV2` at the top of the file (three
`cmpi.l #'LEV2'` sites in the executable) and then indexes the chunks by
position. A tag it does not read cannot break it, so this shipped.

## Reproducing this

```
python tools/lev2.py                                   # all sixteen, side by side
python tools/render.py _work/unpacked/Levels/Outside/CowTree.Lev
python tools/ogfx.py   _work/unpacked/Levels/Outside/CowTree.Lev
```
