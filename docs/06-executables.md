# The four executables

The startup script runs one program. It loads three more.

| | Hunks | Size | Memory | Reloc32 | Library calls |
|---|--:|--:|---|--:|--:|
| `Speris.exe` | 1 CODE | 1,647,128 | **chip** | 3,404 | 72 |
| `Speris-Options` (decrunched) | 1 CODE | 765,544 | **chip** | 1,299 | — |
| `speris-end` (decrunched) | 1 CODE | 667,316 | **chip** | 307 | — |
| `speris-logos` (crunched) | 1 CODE | 378,624 | any | 147 | **0** |

Every one is a **single hunk**. There are no overlays in the AmigaDOS sense,
no BSS, no DATA — code and data are one block, and the loader is told where
to put it and nothing else.

## 1.6 MB of chip RAM

`Speris.exe` asks for its 1,647,128 bytes in **chip memory**. A CD32 has 2 MB
of chip and no fast RAM at all, so the game executable alone occupies 80 % of
the machine's memory, and everything it then loads — a level is up to 527 KB
unpacked — has to fit in what is left plus whatever the OS gives back.

That is the reason for the design of the rest of the disc: levels are split
into an outdoor and an indoor file per region, the indoor ones carry no
object graphics at all, and the whole thing is crunched at better than 2:1.
The memory budget explains the file layout.

## Two of the three loaded programs are also chip

`Speris-Options` and `speris-end` are chip-memory hunks too; `speris-logos`
is the only one that will live anywhere. They are loaded one at a time,
having been named in the executable as `Speris-1:Speris-Logos`,
`Speris-2:Speris-Options` and `Speris-4:Speris-End` — the
[floppy paths](04-boot-chain.md), unchanged.

## Libraries

Five, all opened by name from `Speris.exe`:

```
graphics.library   dos.library   intuition.library
lowlevel.library   nonvolatile.library
```

`lowlevel.library` and `nonvolatile.library` ship in `Libs/` because they are
CD32 additions — the pad reader and the flash-memory save store — and because
they only entered the Workbench distribution with 3.1, so a title could not
assume a machine had them. The other three are Kickstart. `input.device` is
named as well.

Commodore's developer notes list exactly five modules as new for the console:
`lowlevel.library`, `nonvolatile.library`, `freeanim.library`, `cd.device`
and the CD-ROM file system. This disc uses four of the five — the two it
ships, `freeanim.library` from ROM at boot, and `cd.device` once, from a
384-byte command — and nothing else about it is CD32-specific at all.

Seventy-two `4E AE` library calls in 1.6 MB is very few, and the top offsets
are `-30`, `-552` (`OldOpenLibrary`), `-414` (`CloseLibrary`), `-54`, `-36`,
`-228` and `-270` — the unlabelled ones sit on whichever library base happens
to be in `a6`, which is not always `exec`. This is a program that borrows AmigaDOS to open
files and then talks to the hardware directly. `speris-logos` makes **zero**
library calls at all.

## AGA, definitively

The absolute-address register histogram is dominated by two registers:

```
$DFF106  BPLCON3   x47
$DFF180  COLOR00   x46
```

and they occur in this pattern:

```
002260  move.w  #$0000,$DFF106      ; BPLCON3, LOCT = 0  -> high nibbles
002268  move.w  #$0000,$DFF180      ; COLOR00
002270  move.w  #$0200,$DFF106      ; BPLCON3, LOCT = 1  -> low nibbles
002278  move.w  #$0000,$DFF180      ; COLOR00
```

That is the AGA 8-bit-per-gun colour write, twice through the same colour
register with the LOCT bit toggled. Combined with the
[24-bit palettes in the level files](08-graphics.md), there is no ambiguity:
this is a real AGA title, not an ECS game on AGA silicon.

Most register access goes through a base register — `$00DFF000` is loaded
57 times — so the absolute histogram undercounts. The platform notes warn
about the opposite mistake (a program that writes everything absolutely);
this disc is the case that warning was contrasted with, and the fix is the
same: **run both** the base-address search and the absolute histogram, and
read whichever one is not empty.

## Akiko: not used

```
movea.l #$B80000,An            0
lea     $B80000,An             0
$B80038 (the C2P port)         0
cmpi.l  #$C0DE0000 (Akiko id)  0
```

The 32 matches for the byte pattern `00 B8 00` in the executable are all
inside data — palettes and offset tables — and none of them is a pointer
load. The CD32's one genuinely new piece of silicon is untouched, which puts
this disc with Marvin's and *Prey* and against Dragonstone, the only one so
far that drives Akiko directly.

## A crash handler in the shipping build

`Speris.exe` and `Speris-Options` both carry a 68000 exception handler with
a full-screen register dump —

```
D0 = 00000000  A0 = 00000000
…
SR = 0000      PC = 00000000
VBR = 00000000
V = 0    X = 0    O = 0    C = 0
```

— and ten named vectors: Bus error, Address error, Illegal instruction,
Division by Zero, CHK, TrapV, Privilege violation, Trace, Line A, Line F.
A developer's guru-catcher, installed and left in the retail master. See
[12-leftovers.md](12-leftovers.md).

## Reproducing this

```
python tools/hunk.py _work/root/Speris.exe
python tools/scan.py _work/root/Speris.exe
python tools/m68k.py _work/root/Speris.exe 0x2240 120
```
