# The disc image

## The cue sheet

```
CATALOG 0000000000000
FILE "Speris Legacy, The (1995)(Ocean - Team 17)[!][cp code].iso" BINARY
  TRACK 01 MODE1/2048
    INDEX 01 00:00:00
```

One data track and nothing else. No audio track, so every note of music in
the game is a file — see [09-audio.md](09-audio.md).

The `CATALOG` is **thirteen zeros**. Of the five Amiga CD masters documented
across these pipelines this is the third pattern for that field: Dragonstone
omits it, Marvin's and *Prey* carry real EAN-13 barcodes, and this one carries
a syntactically valid placeholder that means nothing. A `CATALOG` line is not
evidence of a catalogue number until you read it.

| | |
|---|---|
| Image | 5,027,840 bytes = **2,455 sectors** |
| SHA-1 | `f2cf648b2025a9fe77325e85b8d977814b3f2bf1` |
| Volume declares | **2,303 sectors** |
| Beyond the declared volume | 152 sectors, **all zero** |
| Share of a 333,000-sector CD | **0.74 %** |

For comparison, Dragonstone uses 3.2 %, *Prey* 18 %, Marvin's 60.7 %. A
complete action RPG with sixteen levels, twelve pieces of music and its whole
script fits in three quarters of one percent of the disc it shipped on.

## Volume descriptors

Primary volume descriptor at 16, **duplicated at 17**, terminator at 18 —
the one habit that has held on every Amiga CD disc so far, across two
mastering tools.

| Field | Value |
|---|---|
| System identifier | `CDTV` (padded with spaces) |
| Volume identifier | `SPERIS` (padded with NULs) |
| Volume space size | 2,303 |
| Path tables | L at **20**, M at **19** |
| Root directory | LBA **32**, 2,048 bytes |
| Data preparer | `" - ISOCD 1.04 by Pantaray, Inc. USA -"` |
| Application identifier | **empty** |
| Publisher, volume set | **empty** |
| Creation date | **`1996011020475200`** — 1996-01-10 20:47:52 |
| Modification date | empty |
| Application use | `00 'FS' 00 00 'TM' 00 14 00 00 56 88 00 00 00 15` |

Two things to note against the platform notes' checklist.

**The preparer field has no name in front of it.** Every other ISOCD disc
seen so far puts the operator's name before the tool's advertisement —
`Sajjad Majid - ISOCD 1.04 …`, `Stewart.. - ISOCD 1.04 …`,
`Almathera - ISOCD 1.04 …`. Here the string begins with a space and a dash.
Whoever cut this master left the name box empty, and the tool wrote its
signature anyway. The **application identifier** is empty too, where the
other three discs put the title, the genre and the medium.

**The volume starts at 19, not 6019.** *Prey*'s master pads 6,000 sectors of
nothing before the volume; this one does not. The lesson from *Prey* stands —
read the field, do not assume — but the ordinary case is still the ordinary
case.

## The sector map

Built against the **declared** 2,303 sectors, not the 2,455 in the image:

```
declared volume: 2303 sectors; image: 2455 sectors (152 beyond)
unclaimed inside the declared volume: 43 sectors in 2 runs
   LBA    21..31      11 sectors  9842 non-zero bytes   <- the .TM block
   LBA  2271..2302    32 sectors     0 non-zero bytes   <- all zero
beyond the declared volume: 311296 bytes, 0 non-zero
```

Two runs, and both are already known quantities:

- **LBA 21–31** is the `.TM` block the volume descriptor points at. Eleven
  sectors, not one — which is the finding, and it has
  [its own document](02-trademark-block.md).
- **LBA 2271–2302** is **32 all-zero sectors** at the end of the volume.
  Marvin's Marvellous Adventure has 32 all-zero unclaimed sectors. *Prey*'s
  CD32 master has 32 all-zero unclaimed sectors. This is now **three of three
  ISOCD 1.04 discs with exactly 32**, and the non-ISOCD CDTV master has none.
  That is a tool signature, and a cheap one to check.

The 152 sectors past the declared end are zero as well, so nothing on this
image hides outside the file system except the trademark block.

## Reproducing this

```
python tools/pvd.py     "Speris Legacy, The (1995)(Ocean - Team 17)[!][cp code].iso"
python tools/isofs.py   "Speris Legacy, The (1995)(Ocean - Team 17)[!][cp code].iso"
python tools/diskmap.py "Speris Legacy, The (1995)(Ocean - Team 17)[!][cp code].iso"
```
