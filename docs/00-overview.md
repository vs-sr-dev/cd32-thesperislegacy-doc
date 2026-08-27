# The Speris Legacy (Amiga CD32) — overview

A Zelda-shaped action RPG by **Binary Emotions**, published by **Team 17**,
on a single-track CD32 disc that uses **0.74 % of a CD**. It is the smallest
disc in this series of pipelines by a wide margin and, so far, the densest.

## What the disc is

| | |
|---|---|
| Title | The Speris Legacy |
| Developer | Binary Emotions (Andy Jolly, Clive Minnican, Ian Jolly, …) |
| Publisher | Team 17 Software Ltd |
| Copyright string on the disc | `(C) 1996 BINARY EMOTIONS.` |
| Master cut | **1996-01-10 20:47:52** |
| Tracks | 1 data (`MODE1/2048`), **no audio track at all** |
| Image | 5,027,840 bytes = 2,455 sectors; the volume declares 2,303 |
| Files / directories | **47 / 10** |
| Bytes on disc / unpacked | 4,514,540 / **8,543,154** |
| Compression | **Imploder `IMP!`, 35 of 47 files, 52.8 %** |
| Colour | **AGA, 24-bit palettes, six bitplanes** |
| Akiko | **not touched** |
| Save system | CD32 `nonvolatile.library` — and the floppy save-disk code as well |
| Copy protection | **manual code table, and the codes are computed, not stored** |

The sleeve and most catalogues say 1995; the disc says 1996 in its copyright
string, in its PVD creation date and in every file timestamp that matters.
The Amiga floppy release came first, and this is a January 1996 conversion
of it.

## What makes it worth a repository

**Everything on the disc opens.** The 35 crunched files are Imploder streams,
and the decruncher for them is in the game's own executable at hunk offset
`0x1E87C` — 350 bytes of 68000 that transcribe directly into Python. With
that in hand the levels, music, text and graphics all come apart:

- a tagged level container, `LEV2`, with seven chunks — palette, tile map,
  tile bank, background animations, object attributes, object placements and
  object graphics — that reproduces **complete level maps** and
  **every sprite frame** ([07](07-level-format.md), [08](08-graphics.md));
- twelve **ProTracker** modules, eight on the disc and four more embedded in
  executables, one of which still carries its composer's message in the
  sample-name slots ([09](09-audio.md));
- the whole script, in 30-character lines ([10](10-text.md), and
  [notes/dialogue.md](../notes/dialogue.md)).

And three things that are worth more than the sum of the format:

1. **The `.TM` block holds the CDTV device driver, on a CD32 disc.** The same
   22,152 bytes, byte for byte, that the 1992 CDTV master of *Prey* carries —
   on a 1996 CD32 master cut with ISOCD 1.04. See
   [02-trademark-block.md](02-trademark-block.md); it settles a question the
   platform notes had left open and corrects a claim they made.

2. **The four-floppy disk layout survives intact.** The startup script makes
   four assigns, `speris-1:` through `speris-4:`, all pointing at `cd0:`, and
   the executable still addresses every one of its 32 data files by the floppy
   volume it used to live on. The build timestamps then reproduce the same
   grouping from a completely independent direction
   ([04](04-boot-chain.md), [12](12-leftovers.md)).

3. **The copy protection is reconstructed.** The number the game demands is
   computed from a six-coefficient polynomial per table, not looked up, so all
   seven printed tables can be regenerated from the executable and checked
   against a scan of the card. They match.
   ([11](11-copy-protection.md), [notes/copy-protection-tables.md](../notes/copy-protection-tables.md)).

## The documents

| | |
|---|---|
| [01](01-disc-image.md) | The image, the cue sheet, the volume descriptors, the sector map |
| [02](02-trademark-block.md) | **The `.TM` block, and why this disc changes what it means** |
| [03](03-filesystem.md) | 47 files, 10 directories, and what the timestamps say |
| [04](04-boot-chain.md) | The startup script, `c/`, and the four assigns |
| [05](05-compression.md) | **Imploder: the format, and the decruncher taken out of the game** |
| [06](06-executables.md) | Four programs, one of them 1.6 MB of chip RAM |
| [07](07-level-format.md) | **`LEV2`: seven chunks, sixteen levels** |
| [08](08-graphics.md) | Tiles, sprites, masks, and 24-bit AGA palettes |
| [09](09-audio.md) | Twelve ProTracker modules and a hidden message |
| [10](10-text.md) | The script, the font, and data wrapped in hunk format |
| [11](11-copy-protection.md) | **The code tables, recovered** |
| [12](12-leftovers.md) | **Everything left behind** |
| [13](13-open-questions.md) | What is still open |

## A note on sources

Where Commodore's own *Amiga CD32 Developer Notes* (19 May 1993, confidential
at the time) settle something, they are quoted and marked as such — the boot
requirement for the `.TM` block ([02](02-trademark-block.md)), the
`freeanim.library` idiom and the model startup-sequence
([04](04-boot-chain.md)), and the five modules the console added
([06](06-executables.md)). Everything else here is measured from the disc,
and says so.

Platform-level findings go to
**[cd32-platformnotes-doc](https://github.com/vs-sr-dev/cd32-platformnotes-doc)**
rather than being duplicated here.
