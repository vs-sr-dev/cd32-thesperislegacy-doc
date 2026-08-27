# Compression — the Imploder, and its decruncher

Thirty-five of the 47 files begin `IMP!`. That is the **Imploder**, the Amiga
cruncher by Albert-Jan Brouwer — not RNC ProPack, which is what Dragonstone
used and what the platform notes' checklist tells you to grep for first. The
grep for `RNC` on this disc returns nothing, and stopping there would have
left 6.8 MB unopened.

| | |
|---|---|
| Crunched files | 35 of 47 |
| Unpacked | 6,850,096 bytes from 2,821,482 → **41.2 %** |
| Whole disc | 8,543,154 bytes from 4,514,540 → **52.8 %** |
| Best ratio | `Sandoon-Text.Bin`, 22.2 % |
| Worst ratio | `mod.sharma`, 80.7 % (sample data, already dense) |

`Speris.exe` itself is **not** crunched — 1.6 MB of plain hunk file. Only the
data it loads is.

## The file format

```
offset 0    'IMP!'                     ('ATN!' is also accepted)
offset 4    ULONG  unpacked length
offset 8    ULONG  packed length
offset 12   packed data
            38-byte tail:
              ULONG  initial literal-run length
              UWORD  initial bit buffer; the high byte is a flag
              UWORD  x 8   offset bases
              UBYTE  x 12  offset bit widths, three tiers of four
              ULONG  checksum
```

The overhead is a constant **50 bytes** on every one of the 35 files, which
is what makes the layout easy to confirm before you can decode a single bit.

The eight bases and twelve widths are identical in all 35 files — the
Imploder's defaults:

```
bases  64 128 256 512 | 192 640 1280 4608
bits    6   7   8   9 |   7   9   10   12 |  9  11  13  15
```

and note that `192 = 64+128`, `640 = 128+512`, `1280 = 256+1024`,
`4608 = 512+4096`, i.e. tier *n*'s base is the sum of the powers of two of
the tiers below it. The tables live in the *file*, not in the decruncher, so
a stream could in principle carry its own. None here does.

## Where the decruncher came from

Not from a format description. From the game.

`Speris.exe` at hunk offset **`0x1E87C`**:

```
01E87C  cmpi.l  #$41544E21,(a0)      ; 'ATN!'
01E882  beq.b   $1E88E
01E884  cmpi.l  #$494D5021,(a0)      ; 'IMP!'
01E88A  beq.b   $1E88E
01E88C  bra.b   $1E8BE               ; neither -> return 0
```

350 bytes follow, and they are the whole specification. The routine
decrunches **in place and backwards**: `a4` walks down from the end of the
output, `a3` walks down through the packed stream, and the two must land on
zero together. That last property is the reason this can be trusted — a
decruncher that is even slightly wrong runs off one end or the other.

The bit reader is the classic sentinel-byte arrangement:

```
add.b   d3,d3           ; shift; carry = the bit
bne.s   got_it          ; buffer still has bits
move.b  -(a3),d3        ; refill from the stream, downwards
addx.b  d3,d3           ; the old top bit becomes the new sentinel
got_it:
```

and the decode is: a match length (2, 3, 4, 5, 6–13, or an explicit byte)
which also selects one of four *classes*; then a literal-run length read with
1, 2–4 or 4–14 bits depending on the class; then a match offset read with
6–9, 7–12 or 9–15 bits, again by class, added to one of the eight bases.

## Transcribing it rather than reimplementing it

[`tools/imp.py`](../tools/imp.py) is a line-for-line transcription — the same
registers, the same in-place buffer, the same 16-bit truncations. It worked
on the first file it was pointed at and then on all 35:

```
Speris-Options              371064 ->   770792  exact=True
speris-end                  358872 ->   668596  exact=True
…
Text/Binary/Tunnel-Text.Bin   3618 ->     7748  exact=True
35 decrunched, 0 failed
```

`exact=True` means both pointers finished on zero. Thirty-five for
thirty-five.

There is a second entry point, [`tools/impraw.py`](../tools/impraw.py), for a
stream stored **without** its 12-byte header — needed for the
[`LEVELDATA` blob](12-leftovers.md) embedded in the executable, where the
header is absent and the unpacked length has to be discovered by running the
decode until the output's first bytes appear.

## Reproducing this

```
python tools/impsurvey.py                   # header census over the disc
python tools/imptail.py                     # the 38-byte tails, side by side
python tools/unpackall.py                   # everything -> _work/unpacked
python tools/m68k.py _work/root/Speris.exe 0x1E87C 420   # the routine itself
```
