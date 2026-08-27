# Leftovers

Things on this disc that were not meant to be read, or were meant to be
removed, or belong to a machine this one is not.

## 1. The four floppies, still there

The startup script assigns `speris-1:` … `speris-4:` to `cd0:` and the
executable still names every data file by the floppy it used to live on.
Thirty-five paths, and they map out the disk release exactly:

| Disk | Contents |
|---|---|
| **1** | `Speris-Logos`, `Levels/Outside/Gilliards.Lev` |
| **2** | `Speris-Options`, Sharma and Gilliards — text, music, outdoor, indoor |
| **3** | CowTree, Outlaws, Sandoon, Tunnel — all four files each |
| **4** | `Speris-End`, Makiah and Spiral — all four files each |

Nothing was renamed and nothing was reorganised. The conversion consists of
four `assign` lines.

**And the build timestamps say the same thing independently.** All 32 level,
music and text files were written on 1996-01-09 in under three minutes, and
sorted by time they fall into exactly these groups:

```
10:46:11 – 10:46:56   gilliards, Sharma        -> disks 1 and 2
10:47:20 – 10:48:13   CowTree, Outlaws,
                      Sandoon, Tunnel          -> disk 3
10:48:32 – 10:49:03   Makiah, Spiral           -> disk 4
```

The crunch script was still walking the floppy set. Two witnesses that never
consulted each other — a string table in an executable, and the file dates in
a directory — and they agree.

One inference worth flagging as an inference: `Speris.exe` is 1.66 MB, which
does not fit on an 880 KB floppy, so the disk release must have shipped it
crunched. The CD32 build ships it plain, and its decruncher accepts `ATN!` as
well as `IMP!` — the two magic numbers the Imploder writes for crunched
executables and crunched data respectively.

## 2. `Egyptian World / Tuten Carmens Tomb`

Every level file carries a 40-byte name field, and in **all sixteen** it says:

```
'   Egyptian World    Tuten Carmens Tomb '
```

There is no Egyptian world in The Speris Legacy, no tomb, and no character
called Tuten Carmen. This is the level editor's template name, copied forward
sixteen times over a year of development and never once corrected — because
the field is not shown to the player and nothing validates it.

The blob discussed in §7 below carries the same name, which is how it was
identified as a level at all.

## 3. `Makiah-2.Lev` shipped with a corrupted chunk tag

```
expected  42 47 46 58   "BGFX"
actual    42 47 00 65   "BG\0e"
```

Two bytes wrong in the retail master. The level works: the engine validates
`LEV2` at the top of the file — there are three `cmpi.l #'LEV2'` sites in
`Speris.exe` — and then finds its chunks through the offset table without
ever looking at a tag again. A field nothing reads cannot fail a check that
does not exist, so nobody found out.

## 4. A crash debugger in the retail build

`Speris.exe` and `Speris-Options` both install a 68000 exception handler that
paints a full register dump:

```
D0 = 00000000  A0 = 00000000
 …
SR = 0000      PC = 00000000
VBR = 00000000
V = 0    X = 0    O = 0    C = 0
```

with ten named vectors — Bus error, Address error, Illegal instruction,
Division by Zero, CHK, TrapV, Privilege violation, Trace, Line A emulation,
Line F emulation. A developer's tool, shipped.

## 5. Hardware the CD32 does not have

**Floppy save-game code.** Alongside the CD32's NV-RAM messages —

> `Error: File not saved. There is not enough space left in the NV-Ram, select a file to delete…`

— the executables carry a complete second set for saving to disk:

> `Error: No save-game disk in drive. Insert a save-game disk and try again.`
>
> `Error: Disk is write protected. Write-Enable disk and try again.`
>
> `--- Format Warning --- Formatting will erase existing disk contents and create a save-game disk.`

with `DF0:` named in the code. Both paths ship; only one can run.

**A disk-swap prompt.** `Speris.exe` at `0x7824`:

> `Insert disk ? and press mouse/fire button`

**A keyboard.** A rawkey-to-ASCII table in `Speris.exe`, and in
`Speris-Options` a full Amiga key-name list — `CURSOR-UP`, `LEFT-AMIGA`,
`HELP`, `5 (KEYPAD)` — for a key-redefinition screen. The options menu offers
four control methods:

```
KEYBOARD        JOYSTICK-1BUTTON        JOYPAD-2BUTTON        JOYPAD-CD32
```

and `KEYBOARD` is the one the string table lists first.

**A printer.** `devs/system-configuration` contains `EpsonX[CBM_MPS-1250]` —
a configured printer driver, on a console, in a file no program on the disc
opens.

**`setpatch`.** 13,484 bytes of it, version 40.16, never run — and now
explainable. The model startup-sequence in Commodore's developer notes opens
with `C:SetPatch QUIET`, and Speris follows that template's explicit-`c:`
convention line for line while omitting the SetPatch call itself. The line
went; the file stayed.

## 6. The message in the title music

`Speris-Options` holds a ProTracker module whose sample-name slots were never
stripped, unlike the eight music files on the disc. Ian Ford used them for a
letter, a greets list and a BBS number — see [09-audio.md](09-audio.md) for
the whole thing. It ends:

```
-:call the best bbs:-
    digital candy
 +44 (0)191 232 5527
(c) binary emotions
```

## 7. `LEVELDATA` — a crunched level inside the executable

At hunk offset `0x83A5C` of `Speris.exe` there is the ASCII label
`LEVELDATA\0`, and immediately after it 33,172 bytes whose last 38 are a
**well-formed Imploder trailer** — the standard eight offset bases, the
standard twelve bit widths, an initial literal count and a checksum.

Decoding backwards from that trailer consumes exactly the 33,134 bytes down
to the label and emits, as the last thing it writes, a valid `LEV2` header: a
total length of 96,912, the `Egyptian World / Tuten Carmens Tomb` name, a
1,044-byte `PAL` and a 7,696-byte `MAP` declaring a **60 × 64** grid.

Then it stops checking out. `BGFX` claims a length of 3.3 billion, the map's
tile indices run to 50,678 against a bank of 264, and wrapping the blob in a
synthetic `IMP!` header does not verify. The palette is the clincher: from
entry 3 onward it is **CowTree Island's palette exactly**, with the first two
entries wrong.

So this is not a cut level. It is a **build buffer that still holds part of a
crunched level** — the deepest part of the stream survived, the rest was
overwritten before the executable was linked. 60 × 64 matches no level on the
disc, but with the map body corrupt that number is not evidence of anything.

Worth recording because it is the same class of accident as the Commodore
`exec` fragment in the trademark block: a buffer that went to a pressing
plant with somebody's working data still in it.

## 8. Names that changed

| On the disc | Internally |
|---|---|
| `Music/Mod.Sandoon` | module titled **`sanddune`** |
| `Speris.exe` says `Gilliards.Lev`, `Mod.Gilliards`, `Mod.Sharma` | the files are **`gilliards.lev`, `mod.gilliards`, `mod.sharma`** |
| — | `Speris.exe` embeds a module called **`effects-2`**; there is no `effects-1` |

## 9. The object names

`OATS` records open with the developers' own labels rather than anything the
player sees, and they were never tidied: `Mad cow`, `poo guard`,
`green midget`, `Burger beast`, `One-Eyed-Willy`, `Skele-Boy`, `Spikey-Joes`,
`Thief Twins #1`, `spikey red floater`, `STATUE-warp`, `Jess - security`.
Capitalisation is inconsistent within single levels — `ogert` and `Ogert`,
`skeleton` and `Skele-Boy`. All sixteen lists are in
[notes/object-inventory.md](../notes/object-inventory.md).

## 10. The credits, in full

From `speris-end`:

| | |
|---|---|
| Game design and concept | Andy Jolly |
| Programming and game code | Clive Minnican |
| Graphics | Ian Jolly |
| Music | Ian Jolly, Ian Ford, Keith Baker |
| Additional programming | Phill Boag-Butcher |
| Creative director | Martyn Brown |
| Project management | Martin O'Donnell, Phil Quirke-Webster, Richard Baguley |
| QA & playtesting | Phil Quirke-Webster, Sara Woodward, Paul Kilburn, John Eggett, Craig Jones, Paul Field |

> Special thanks to Sara Woodward - Queen of Speris.
>
> Watch out for other great products from Binary Emotions.

The copyright line reads `(C) 1996 BINARY EMOTIONS. PUBLISHED BY TEAM 17
SOFTWARE LTD.` — and the game is usually catalogued as a 1995 Team 17 title.
