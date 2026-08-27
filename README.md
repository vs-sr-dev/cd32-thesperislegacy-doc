# cd32-thesperislegacy-doc

**Documentation of the Amiga CD32 release of *The Speris Legacy*** — Binary
Emotions / Team 17, master cut **1996-01-10**. A Zelda-shaped action RPG on a
single-track disc that uses **0.74 % of a CD**, and comes apart completely.

→ Start at **[docs/00-overview.md](docs/00-overview.md)**.

Analysis and documentation only. No game data is redistributed here — the
tools read a disc image you supply.

## What came out of it

**Everything on the disc opens.** 35 of the 47 files are **Imploder** (`IMP!`)
streams, and the decruncher for them is 350 bytes of 68000 inside the game's
own executable at hunk offset `0x1E87C`. Transcribing it register-for-register
into Python decrunched all 35 files exactly on the first attempt — and with
that, the levels, sprites, music, script and menus all open.

![Cow Tree Island, rebuilt from the level file](docs/img/cowtree-map.png)

*Cow Tree Island: 140 × 112 tiles rebuilt from `CowTree.Lev` — its own tile
bank, its own 24-bit palette, its own map grid.*

Three findings reach past this one title.

### The `.TM` block holds the CDTV device driver — on a CD32 disc

The volume descriptor points at **22,152 bytes at LBA 21**, not the 2,048 that
three previous CD32 discs carry, and what is there is not the Commodore
trademark banner. It is `cdtv.device` 35.2 by Carl Sassenrath, and its SHA-1
`fd3e764e6393974dea05612909e25ddb2124eb8b` is **byte-identical to `/CDTV.TM`
on the 1992 CDTV master of *Prey***, three and a half years and one console
apart.

That corrects a claim the platform notes had reasoned to on four discs: the
contents of the `.TM` block are not determined by the console. They are
whatever file the person cutting the master happened to feed the mastering
tool. → [docs/02-trademark-block.md](docs/02-trademark-block.md)

### The copy protection is reconstructed, not just described

The disc will not start until you type a number from a printed card — seven
tables, 50 rows by 17 columns, 5,950 three-digit numbers. **None of them is
on the disc.** They are computed by a six-coefficient polynomial per table,
found at offset `0xA624` of the decrunched front-end overlay:

```
s    = A*(row² · col) + B*(col² · row) + C*(row · col) + D·row + E·col + F
code = 999 − (s mod 700)
```

with every multiply truncated to 16 bits the way the 68000's `MULU.W` does.
All seven tables are regenerated in
**[notes/copy-protection-tables.md](notes/copy-protection-tables.md)** and
verified against photographs of the card — Table A row 2 matches all
seventeen columns exactly, and every disagreement anywhere is a digit the
degraded scan renders ambiguously.
→ [docs/11-copy-protection.md](docs/11-copy-protection.md)

### The four-floppy release is still inside the CD32 build

The startup script is seven lines, and four of them assign `speris-1:`
through `speris-4:` to `cd0:`. The executable still addresses all 32 of its
data files by the floppy each one used to live on. Then the build timestamps
— every level, music and text file written on 1996-01-09 in under three
minutes — fall into **exactly the same four groups**, from a direction that
has nothing to do with the strings.
→ [docs/12-leftovers.md](docs/12-leftovers.md)

## Also in here

| | |
|---|---|
| `LEV2` | The level container: seven chunks, sixteen levels, all sixteen rendered — [docs/07](docs/07-level-format.md) |
| Graphics | 16 × 16 tiles in six planes, **genuine 24-bit AGA palettes** (the nibble test comes out at 38 %, not 100 %), and three per-pixel property planes per tile — [docs/08](docs/08-graphics.md) |
| Audio | Twelve ProTracker modules — eight files, four embedded — and one that kept its sample names — [docs/09](docs/09-audio.md) |
| Text | The whole script in 30-character lines, and a font with no apostrophe — [docs/10](docs/10-text.md), [notes/dialogue.md](notes/dialogue.md) |
| Leftovers | A crash debugger, floppy save code, a keyboard map, a printer driver, a corrupted chunk tag that shipped, and a musician's message with a BBS number — [docs/12](docs/12-leftovers.md) |

![Object frames from Cow Tree Island](docs/img/cowtree-objects.png)

*266 object frames from one level, six planes deep, drawn against their masks.*

## The pieces that were surprising

- **Every level is named `Egyptian World / Tuten Carmens Tomb`.** All sixteen.
  The editor's template name, never once corrected, because nothing shows it
  and nothing checks it.
- **`Makiah-2.Lev` shipped with `BGFX` corrupted to `BG\0e`** and works,
  because the engine validates `LEV2` and then indexes chunks by offset.
- **`setpatch` 40.16 ships and is never run** — the newest SetPatch of the
  four CD32 discs documented so far, and the only dead one.
- **The `CATALOG` line is thirteen zeros.** A syntactically valid placeholder.
- **Akiko is never touched**, and the only `cd.device` call on the whole disc
  is a 384-byte boot command that sets double speed.

## Layout

```
docs/       the write-up, 00–13
notes/      generated inventories: dialogue, objects, files, code tables
tools/      the Python used, all of it re-runnable
```

## Running the tools

Put a `.iso` of the data track in the repository root, then:

```
python tools/pvd.py      "…iso"      # volume descriptors
python tools/tmblock.py  "…iso"      # the .TM block, by following the pointer
python tools/isofs.py    "…iso"      # the file system
python tools/diskmap.py  "…iso"      # what no file claims
python tools/extract.py  "…iso"      # -> _work/root
python tools/unpackall.py            # -> _work/unpacked  (all 35 Imploder files)
python tools/lev2.py                 # all sixteen levels, side by side
python tools/render.py _work/unpacked/Levels/Outside/CowTree.Lev
python tools/ogfx.py   _work/unpacked/Levels/Outside/CowTree.Lev
python tools/cpcode.py all           # the copy-protection tables
```

Needs Python 3, Pillow for the renderers, and `capstone` for `tools/m68k.py`.

## Platform-level findings

Anything true of the *format* rather than of this title goes to
**[cd32-platformnotes-doc](https://github.com/vs-sr-dev/cd32-platformnotes-doc)**,
the shared Amiga CD32 / CDTV checklist, rather than being duplicated here.
This disc contributed the `.TM` correction, the Imploder section, a fourth
confirmation of ISOCD's 32 trailing zero sectors, and a third pattern for the
`CATALOG` field.

## Related

- [cd32-prey-doc](https://github.com/vs-sr-dev/cd32-prey-doc)
- [cd32-dragonstone-doc](https://github.com/vs-sr-dev/cd32-dragonstone-doc)
- [cd32-marvinsmarvellousadventure-doc](https://github.com/vs-sr-dev/cd32-marvinsmarvellousadventure-doc)
- [cd32-platformnotes-doc](https://github.com/vs-sr-dev/cd32-platformnotes-doc)
