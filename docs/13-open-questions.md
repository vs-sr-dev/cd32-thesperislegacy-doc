# Open questions

What this pass did not settle, roughly in order of how cheaply it could be.

## 1. `speris-logos` — 378 KB not opened

The one substantial file on the disc whose contents were not decoded. One
hunk, "any" memory, 147 relocations, **zero library calls** — so it drives
the hardware itself and holds the title artwork in some arrangement of its
own. It contains no `LEV2` container, no ILBM, and no ProTracker module.

The obvious next step is the one that worked everywhere else: find its own
loader, and read the geometry out of the code rather than guessing it. There
are 27 absolute custom-chip writes to work back from.

## 2. `BANI` — background animations

The chunk parses (tag, length, count) and its record offsets are all
**zero**, on every level that has one. Either the offset table is unused and
the records are found some other way, or the animations are addressed by
index into a fixed-stride array. 9 records on CowTree Island, 17 on
Gilliards, 0 on several indoor levels. Not decoded.

## 3. `OPOS` — 196 bytes per placed object

The record size is certain and the count is certain; the fields are not.
The first bytes of record 0 on CowTree Island are `80 40 80 00 00 06 00 00
00 0b 00 04`, and pairs of longs recur through the record in a way that looks
like coordinate lists. Cross-referencing an object's `OPOS` record against
where it actually stands in the rendered map would settle the coordinate
fields in an afternoon.

## 4. The four attribute bytes per tile

`BGFX` ends with `N × 4` bytes and only **18 distinct values** occur across
CowTree Island's 560 tiles, with the top bit of the first byte carrying most
of the variation. What the other bits mean is open — and so is the division
of labour between these and the
[three per-pixel property planes](08-graphics.md).

## 5. Where indoor object graphics come from

Every indoor level's `OGFX` chunk is ten bytes: a header and no records.
The objects are still placed and still named. So the frames come from
somewhere — most likely a bank inside `Speris.exe`, which would be findable
by looking for the same 12-byte frame header the `OGFX` records use.

## 6. The Imploder checksum

Each 38-byte tail ends with a longword that no test tried here reproduces.
Not needed to decrunch, and all 35 files decoded exactly without it, but a
known algorithm would let a rebuilt file be validated rather than merely
decoded.

## 7. `effects-1`

`Speris.exe` embeds a module titled `effects-2`. There is no `effects-1` on
the disc and none embedded in the other three executables.

## 8. Does the floppy release differ?

Step 15 of the platform notes' order of work, and the one that has caught
that document being wrong before. The Amiga disk release of The Speris
Legacy exists, came first, and — if the `Speris-1:`…`Speris-4:` paths are to
be believed — has the same 32 data files under the same names. A byte-for-byte
diff would settle several things at once:

- whether the level files are **identical** or were re-crunched for the CD;
- whether the AGA 24-bit palettes are in the floppy build too, or were added
  for CD32 (the disk release ran on ECS machines);
- whether the floppy `Speris.exe` is `ATN!`-crunched, as §1 of
  [12-leftovers.md](12-leftovers.md) infers but does not prove;
- whether the copy-protection coefficients are the same, which would mean
  one printed card served both releases.

This is the highest-value single step left and nothing here substitutes for
it.

## 9. Two questions for the format, not the title

Both are recorded in
[cd32-platformnotes-doc](https://github.com/vs-sr-dev/cd32-platformnotes-doc):

**How many CD32 discs carry `CDTV.TM`?** This one does — the
[same 22,152 bytes](02-trademark-block.md) as a 1992 CDTV master. One disc
makes it possible; a second would make it a habit. The check takes thirty
seconds per disc and the notes now carry all the hashes to check against.

**Is 32 all-zero unclaimed sectors always ISOCD?** Three of three ISOCD 1.04
discs have exactly 32; the one non-ISOCD master has none. A fourth
confirmation would make it a usable fingerprint on its own.
