# The file system

47 files in 10 directories. The complete listing with hashes is in
[notes/file-inventory.md](../notes/file-inventory.md); this is the shape.

```
/  Speris.exe               1,660,796   the game
   Speris-Options             371,064   front end, options, copy protection
   speris-logos               265,068   logo sequence
   speris-end                 358,872   ending and credits
   s/startup-sequence             130
   c/                       (7 files)   assign, cd_Double, FreeAnim, EndCLI,
                                        Run, RunBack, setpatch
   devs/system-configuration      232
   Libs/                    (2 files)   lowlevel.library, nonvolatile.library
   Levels/Outside/          (8 files)   the overworld of each region
   Levels/Inside/           (8 files)   the interiors of each region
   Music/                   (8 files)   one module per region
   Text/Binary/             (8 files)   one script per region
```

## Eight regions, four files each

The whole game is **eight regions** — CowTree, Gilliards, Makiah, Outlaws,
Sandoon, Sharma, Spiral, Tunnel — and each has exactly one outdoor level, one
indoor level, one music module and one script. Thirty-two files in a perfect
8 × 4 grid, plus four executables and the AmigaDOS furniture. There is no
loader table to find because the naming *is* the table.

## The case of the filenames

Six of those thirty-two files break the naming convention:

| Convention | Actual |
|---|---|
| `Levels/Outside/Gilliards.Lev` | **`gilliards.lev`** |
| `Music/Mod.Gilliards` | **`mod.gilliards`** |
| `Music/Mod.Sharma` | **`mod.sharma`** |

The executable spells all three with capitals. AmigaDOS is case-insensitive,
so it works, and nobody noticed. It is a small thing, but it is the kind of
small thing that catches tooling: the first pass of the renderer written for
this repository globbed `*.Lev` and silently produced fifteen maps out of
sixteen.

Gilliards and Sharma are also the two regions written first in the build (see
below). Whatever script normalised the names was applied to the other six.

## Timestamps

No dead clock, no 1978 AmigaDOS epoch, no MS-DOS 1980 epoch. **Every
timestamp on this disc is real**, and they fall into four sittings:

| When | What |
|---|---|
| **1995-12-08 19:36:46 – 19:37:08** | `c/` and `devs/` — the AmigaDOS boot furniture, copied in 22 seconds |
| **1996-01-08 11:16:58 – 11:20:07** | `speris-logos`, `Libs/`, `speris-end` |
| **1996-01-09 10:46:11 – 10:49:03** | **all 32 level, music and text files — in 2 minutes 52 seconds** |
| **1996-01-10 13:29 / 20:31 / 20:41** | `s/startup-sequence`, `Speris-Options`, `Speris.exe` |

Two things fall out of that.

**The final build went on the disc six minutes after it was linked.**
`Speris.exe` is stamped 20:41:41 and the PVD's creation date is **20:47:52**.

**The batch crunch ran disk by disk.** Sort the 1996-01-09 files by time and
they come out in three groups: Gilliards and Sharma at 10:46, then CowTree,
Outlaws, Sandoon and Tunnel from 10:47 to 10:48, then Makiah and Spiral at
10:48–10:49. Within each group the order is text, music, outdoor, indoor.
That grouping is not alphabetical and it is not the directory order — it is
[the four-floppy layout](04-boot-chain.md), reproduced from a direction that
has nothing to do with the strings in the executable. Two independent
witnesses to the same thing is worth more than either alone.

## Sorting by timestamp first

Free, and on this disc it gave up the build order, the split between the
December boot furniture and the January game, and the six-minute gap before
the master was cut — all before a single file had been opened.

```
python tools/isofs.py "Speris Legacy, ….iso" | sort
```
