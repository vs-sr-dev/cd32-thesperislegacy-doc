# Audio

There is no audio track on the disc. Every note in the game is a
**ProTracker module**, and there are twelve of them: eight as files, four
compiled into executables.

## The eight on the disc

| File | Internal title | Patterns | Samples | Unpacked |
|---|---|--:|--:|--:|
| `Music/Mod.CowTree` | `cowtree` | 19 | 11 | 118,180 |
| `Music/mod.gilliards` | `gilliards` | 33 | 13 | 108,438 |
| `Music/Mod.Makiah` | `makiah` | 13 | 9 | 116,746 |
| `Music/Mod.Outlaws` | `outlaws` | 34 | 17 | 157,168 |
| `Music/Mod.Sandoon` | **`sanddune`** | 23 | 13 | 96,162 |
| `Music/mod.sharma` | `sharma` | 20 | 23 | 168,540 |
| `Music/Mod.Spiral` | `spiral` | 35 | 11 | 115,140 |
| `Music/Mod.Tunnel` | `tunnel` | 15 | 10 | 103,566 |

Standard four-channel `M.K.` modules, and standard in the strictest sense:
for every one of the eight,

```
1084 + patterns*1024 + sum(sample lengths) == file length
```

exactly. 231 patterns and 779 KB of samples in total.

Two things stand out.

**The sample-name slots are blanked.** All 22 bytes of every sample name in
all eight modules are zero. Somebody ran the files through a stripper before
they went on the disc — which is normal practice for shipping modules, and
which makes the one that *escaped* it much more interesting.

**`Mod.Sandoon` is internally called `sanddune`.** The region is Sandoon in
every filename, every level, every script and every string in the
executables. The module kept the earlier name.

## The four inside the executables

| Where | Offset | Title | Patterns | Size |
|---|---|---|--:|--:|
| `Speris.exe` | `0x062AEC` | **`effects-2`** | 16 | 43,828 |
| `Speris-Options` | `0x00BA0C` | `title` | 22 | 203,632 |
| `speris-end` | `0x005810` | `ending` | 13 | 169,682 |
| `speris-end` | `0x02EEE2` | **`rene renole`** | 25 | 149,206 |

`effects-2` is the sound-effect bank: sixteen patterns and four samples,
written as a module so the same replayer handles it. Its name implies an
`effects-1` that is not on the disc.

`speris-end` carries **two** modules — the ending music and a second,
`rene renole`, for the credits roll.

## The message in `title`

The `title` module in `Speris-Options` is the one whose sample names were
never stripped, and this is what is in them, slot by slot:

```
 1  #ian ford / binary
 2  #emotions
 4  pattern 00: title
 5  pattern 22: story
 7  well the game is
 8  virtually finished.
 9  so i'm going to take
10  this disk space up
11  by saying a big
12  welldone to all
13  involved in this
14  game.  its our first
15  and definetly not
16  our last.
18  a big shout to..
19  hybrid, dark, ian j.,
20  andy j., phil, ady,
21  dj entity, tymsi,
22  robster the lobster,
23  micheal, hollywood,
24  clive m., vim and all
25  i forgot.
27  -:call the best bbs:-
28      digital candy
29   +44 (0)191 232 5527
31  (c) binary emotions
```

Ian Ford is credited for music in [the ending credits](12-leftovers.md), with
Ian Jolly and Keith Baker. `ian j.`, `andy j.` and `clive m.` in the greets
are Ian Jolly, Andy Jolly and Clive Minnican — the rest of the team. The
phone number belonged to Digital Candy, a Newcastle Amiga BBS.

Slots 18 onwards have **zero sample length**: they hold no audio at all and
exist only to carry text. Slots 4 and 5 are working notes to whoever
integrated the module — which pattern the title loop starts on and which one
the story screen uses.

Nine of the twelve modules on this disc had their names wiped. This one is
inside a crunched executable, and whatever ran the stripper never saw it.

## Reproducing this

```
python tools/findmod.py _work/root/Speris.exe        _work/mods
python tools/findmod.py _work/unpacked/Speris-Options _work/mods
python tools/findmod.py _work/unpacked/speris-end     _work/mods
```

The finder measures each module from its own headers rather than guessing an
end, so the extracted files play.
