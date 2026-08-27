# The `.TM` block — a CD32 disc carrying the CDTV driver

This is the finding that reaches furthest past this title, so it goes first.

## It is required, and Commodore said where to put it

The *Amiga CD32 Developer Notes* (Commodore, 19 May 1993), chapter 3:

> In order to boot, your title must have the Commodore trademark file right
> after the PVD sectors.

Three things at once: the block is called the **Commodore trademark file**, it
is **required for the disc to boot**, and its position is defined relative to
the volume descriptors rather than absolutely. On this disc the descriptors
are at 16–18 and the path tables at 19–20, so it lands at **21**. That is a
consequence of the layout, not a constant — which is exactly why *Prey*, whose
volume starts at 6019, has its block at 6021.

Note what the sentence does *not* say: nothing about the file's contents.

## Follow the pointer, do not compute the position

The primary volume descriptor's application-use area holds:

```
offset 883:  00 'F' 'S' 00 00 'T' 'M' 00 14 00 00 56 88 00 00 00 15
                              ^^^^^^^      ^^^^^^^^^^^  ^^^^^^^^^^^
                              'TM' tag     0x5688       0x15
                                           = 22,152 B   = LBA 21
```

Twenty-two thousand one hundred and fifty-two bytes at LBA 21 — **eleven
sectors, not one**. Sectors 21 through 31, ending exactly where the root
directory begins at 32, and claimed by no directory record.

The platform notes already say never to compute this position. They also
said, on the evidence of three discs, that a CD32-era block is 2,048 bytes.
This disc says otherwise, and it is worth being precise about how: the length
and the LBA were both read from the descriptor, the block ends flush against
the root directory, and the sector map shows the same eleven sectors as
unclaimed. Three independent measurements agree.

## What is in it

```
$ python tools/tmblock.py "Speris Legacy, ….iso" | head
Nu..cdtv 35.2 (6.2.91)
CDTV Device Driver
Copyright (c) 1990, Commodore-Amiga, Inc.
Created by Carl Sassenrath, Ukiah CA
cdtv.device
dmac.semaphore
```

Not the Commodore ASCII-art trademark banner. Not the 876-byte fragment of
Exec's `exec` compilation unit with its debug symbols. **The CDTV device
driver**, by the designer of AmigaOS's Exec kernel — on a CD32 disc mastered
in January 1996.

## And it is the same file, byte for byte

| | |
|---|---|
| Length | 22,152 bytes |
| SHA-1 | **`fd3e764e6393974dea05612909e25ddb2124eb8b`** |

That SHA-1 is the SHA-1 of `/CDTV.TM` on the **1992 CDTV master of *Prey: An
Alien Encounter***, the oldest Amiga CD master documented in these pipelines.
Same 22,152 bytes, same hash, **three years and five months apart**, across
two different consoles, two different mastering tools, two different
countries and two entirely unrelated studios.

## What this settles, and what it breaks

The platform notes had reasoned to this, on four discs:

> Every CDTV and CD32 disc carries a `.TM` file and a pointer to it in the
> volume descriptor. **What is in that file depends on the console** — and the
> `exec` fragment is therefore a **CD32-era** accident.

The first half survives. **The second half does not.** A CD32 disc can carry
`CDTV.TM`, and this one does. So the content of the block is not determined
by the console at all:

> The `.TM` block is **whatever file the person cutting the master fed to the
> mastering tool**. Commodore shipped developers a `.TM` file per console;
> ISOCD copies the bytes it is given into the reserved area and writes the
> length and LBA into the descriptor. It neither knows nor cares which one it
> got. Binary Emotions, cutting a CD32 disc in 1996, handed it the CDTV one.

Which also means the three identical CD32-era hashes recorded in the notes
are evidence about **how widely one particular file circulated**, not about
anything the format guarantees. This disc is the first mismatch, and the
notes said a mismatch would be the interesting result.

## Two smaller points

**There is no `.TM` file in the root.** Both *Prey* masters ship theirs as an
ordinary file as well as embedding it — `/CD32.TM` on one, `/CDTV.TM` on the
other. Here the bytes exist only in the reserved area. The file was on the
developer's machine, not on the disc.

**Nothing on the disc reads it.** The game never opens `cdtv.device` — it
opens `graphics`, `dos`, `intuition`, `lowlevel` and `nonvolatile`, and the
boot script touches `cd.device` once to set double speed. The CDTV driver is
inert cargo. On a CD32 it could not run even if something tried.

## Checking this yourself

```
python tools/tmblock.py "Speris Legacy, The (1995)(Ocean - Team 17)[!][cp code].iso"
```

It finds the `'TM'` tag, reads the length and LBA that follow it, dumps
exactly that many bytes and hashes them. It does not assume sector 21 and it
does not assume 2,048 bytes; on this disc one of those assumptions would have
been right and the other would have thrown away 20,104 bytes.
