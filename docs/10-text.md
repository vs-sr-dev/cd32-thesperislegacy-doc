# Text

## Data wrapped in hunk format

Each of the eight `Text/Binary/*-Text.Bin` files decrunches into an
**AmigaDOS hunk executable** — one CODE hunk, no entry point that is ever
called, and a `HUNK_RELOC32` table:

```
_work/unpacked/Text/Binary/CowTree-Text.Bin: 1 hunks, 20268 bytes
  hunk 0 CODE  19240 bytes  any  reloc32=244
```

The 244 relocations are the point. The file opens with a table of longword
pointers into itself; wrapping the data in hunk format hands the job of
fixing those pointers to `LoadSeg`, so the game does not need relocation code
of its own. The platform notes list this as a pattern to expect on the
format, and it is here in its purest form — the "executable" contains no
executable code at all.

Structure, as far as this pass took it:

```
+0x00  two pointers to +0x14
+0x08  pointers to three tables near the end of the file
+0x14  a table of 12 pointers to conversation nodes, terminated by -1
…      conversation nodes: pointer pairs and -1 terminators
…      the strings
```

## The script

Fixed-width, **30 characters per line**, space-padded, NUL-terminated —
each string is a whole speech bubble already laid out:

```
Hi I`m Cho, tell me about
yourself.
```
```
Cho, help me! The Outlaws have
visited, and threatened me.
If I don`t give them half my
income then they`re going to
do this Pub over. I can offer
you 250 hinks, if you can get
rid of them. Please help me,
otherwise I`m done for.
```

The wrapping was done by hand, at authoring time, and it shows: words are
occasionally split across the boundary because the writer counted characters
rather than words.

Everything is in [notes/dialogue.md](../notes/dialogue.md).

## Why there are no apostrophes

The font's character set is compiled into `Speris.exe` at offset `0x15964`:

```
!?&()[]*+-=.,; _0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz
```

Seventy-nine glyphs, and **no `'`**. So every contraction in the game's
dialogue is written with a backtick: `I`m`, `don`t`, `it`s`. It is not a
typo, it is the only character available.

The story and credits screens in `Speris-Options` and `speris-end` use a
different, larger font and *do* have apostrophes — `he'd found some
respite`, `Gallus's escape` — so the restriction belongs to the in-game
bubble font alone.

## More text than the script

`Speris.exe` also holds the in-world reading matter, which is where most of
the writing went:

- **`The Book of Holiness`**, with a preface by Pastor Jobe, running to
  "…Page 99 — Tell your friends about this book." before Cho gives up;
- **`A History of Gilliards Rhine`**;
- **`Insiders Guide to Our Local People`**, nine pages of gossip about the
  villagers, one per named NPC;
- **`A Concise Dictionary of Riddles`**, with three pages missing, which is
  a puzzle item;
- signs, shop price lists (`Phillis`s Prices`, `Tomski`s Prices`,
  `Dooprect`s Prices`), and item descriptions.

`Speris-Options` carries the ~4,000-word opening story and `speris-end` the
ending and credits.

## One language

English only. No second language file, no language table, nothing in the
executable that switches. Dragonstone shipped three languages and Marvin's
four; this disc is a UK release and behaves like one.

## A keyboard on a console

`Speris.exe` at `0x210BE` holds three rows of a rawkey-to-ASCII table:

```
00qQwWeErRtTyYuUiIoOpP[[]]
112233aAsSdDfFgGhHjJkKlL;
zZxXcCvVbBnNmM,,..
```

and `Speris-Options` holds a complete list of Amiga key names —
`CURSOR-UP`, `LEFT-AMIGA`, `HELP`, `5 (KEYPAD)`, all 100-odd of them — for
its key-redefinition screen. The CD32 has no keyboard.
See [12-leftovers.md](12-leftovers.md).

## Reproducing this

```
python tools/hunk.py _work/unpacked/Text/Binary/CowTree-Text.Bin
python tools/text.py > notes/dialogue.md
python tools/strs.py _work/root/Speris.exe 8
```
