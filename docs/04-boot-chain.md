# The boot chain

## `s/startup-sequence`, in full

```
c:assign speris-1: cd0:
c:assign speris-2: cd0:
c:assign speris-3: cd0:
c:assign speris-4: cd0:
c:FreeAnim
c:cd_double
speris.exe
```

One hundred and thirty bytes, and the first four lines are the most
informative thing on the disc.

## Four assigns to one CD

`speris-1:` through `speris-4:` are the four floppies of the Amiga disk
release. The conversion did not rewrite a single path in the game: it made
all four volume names resolve to the CD and left everything else alone. The
executable still opens, for example,

```
Speris-3:Levels/Outside/CowTree.Lev
Speris-4:Music/Mod.Spiral
Speris-1:Speris-Logos
```

and there are 35 such strings, covering every data file on the disc. The
complete map is in [12-leftovers.md](12-leftovers.md); the short version is
that disk 1 held the logos and Gilliards' overworld, disk 2 the options and
Sharma, disk 3 four regions, disk 4 the ending plus Makiah and Spiral.

It is a two-minute conversion of the loader, and it works perfectly. It also
means the CD32 build never gained a CD-shaped file layout — it is a floppy
game with the floppies replaced by four aliases.

## `c/` — seven commands, three of them run

| File | Size | `$VER:` | Run at boot? |
|---|--:|---|---|
| `assign` | 3,220 | `assign 37.4 (25.4.91)` | **yes**, four times |
| `FreeAnim` | 92 | — | **yes** |
| `cd_Double` | 384 | — | **yes** |
| `setpatch` | 13,484 | `setpatch 40.16 (14.2.94)` | **no** |
| `EndCLI` | 696 | — | no |
| `Run` | 2,568 | — | no |
| `RunBack` | 948 | — | no |

**`setpatch` ships and is never run.** This is the newest SetPatch of the
four discs documented so far — Marvin's has 39.6, *Prey* 40.12, Dragonstone
40.14, this one 40.16 — and it is the only one that is dead weight. Thirteen
kilobytes carried for nothing.

`EndCLI`, `Run` and `RunBack` are the standard Workbench trio that a
developer's boot floppy always has. They were copied along with the rest of
`c/` in that 22-second December burst and never referenced.

## `c/FreeAnim` — 92 bytes, and the library is not on the disc

```
movem.l d0/a0,-(a7)
movea.l 4.w,a6
moveq   #0,d0
lea     $44(pc),a1          ; "freeanim.library"
jsr     -552(a6)            ; OldOpenLibrary
tst.l   d0
beq.s   .out
movea.l d0,a1
jsr     -414(a6)            ; CloseLibrary
.out:
movem.l (a7)+,d0/a0
moveq   #0,d0
rts
```

Open `freeanim.library`, close it, return. There is no `freeanim.library` in
`Libs/`, and that is correct: on a CD32 it lives in the Kickstart ROM, and
opening it is how a program tells the machine to release the memory the boot
animation was using. Dragonstone and Marvin's both touch it too. It is the
one piece of genuinely CD32-specific housekeeping in the boot chain.

## `c/cd_Double` — 384 bytes, and the only use of `cd.device`

One hunk, ten relocations, one library name: `cd.device`. It opens the
device, fills an I/O request

```
move.w  #$0021,$1C(a1)        ; io_Command = 33
move.l  #$000000FE,$28(a1)
move.l  #0,$24(a1)
jsr     -456(a6)              ; DoIO
```

and closes it. Command 33 on `cd.device` is the drive-configuration call;
the name of the file says what it is for. This is the whole of the disc's
CD-drive awareness — the game itself never opens `cd.device` and never
touches Akiko.

## `devs/system-configuration`

232 bytes of Workbench preferences, and it contains

```
EpsonX[CBM_MPS-1250]
```

a configured printer driver, on a games console with no printer port that
anyone uses and no Workbench to read the file. It came off somebody's
development machine with the rest of `devs/` and rode along to the pressing
plant. See [12-leftovers.md](12-leftovers.md).

## What is not here

No `LoadWB`, no `stack`, no `SetPatch`, no `mount`, no assign of `LIBS:` —
`Libs/` sits in the root and the game opens `lowlevel.library` and
`nonvolatile.library` from there through the default `LIBS:` path. Seven
lines of script and the game has the machine.
