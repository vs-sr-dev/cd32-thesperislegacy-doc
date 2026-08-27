# The copy protection, recovered

The CD32 release will not start until you type a number off a printed card.
Seven tables, A to G, fifty rows by seventeen columns, every cell a
three-digit number. The card is not on the disc and the game does not say
which numbers are right — it just accepts or rejects.

**None of those 5,950 numbers is stored anywhere on the disc.** They are
computed, which means the whole card can be rebuilt from the executable.
It is: [notes/copy-protection-tables.md](../notes/copy-protection-tables.md).

## Finding it

The prompt lives in the decrunched `Speris-Options` overlay, as a template
with placeholders filled in at runtime:

```
0xA6C0  ----           ENTER NUMBER AT:                     TABLE ?, ROW ??, COL ?
0xA718        NUMBER CORRECT, THANK YOU.
0xA744        WRONG NUMBER, ONE MORE TRY...
0xA770        WRONG AGAIN, NO TRIES LEFT...
```

Two tries, then it stops. Immediately before the strings, at `0xA624`, is
the routine that produces the expected answer, and immediately after them, at
`0xA694`, is a 42-byte table.

Searching for the *numbers* would have found nothing. What found it was the
two constants at the end of the routine:

```
00A674  move.l  #$2BC,d4        ; 700
00A67A  divu.w  d4,d3
00A67C  swap    d3              ; remainder
00A67E  andi.l  #$FFFF,d3
00A684  move.l  #$3E7,d0        ; 999
00A68A  sub.l   d3,d0           ; 999 - (s mod 700)
```

999 minus something in 0–699 gives 300–999, which is exactly the range of
values printed on the card. That is what identified the routine.

## The algorithm

```
00A628  subq.l  #1,d2           ; table, 1-based -> 0-based
00A62A  lea     $A694(pc),a2    ; the coefficients
00A62E  move.l  d2,d7
00A632  move.b  (a2,d7.w),d6    ; A
00A636  move.l  d0,d2
00A638  mulu.w  d2,d2           ;   row^2
00A63A  mulu.w  d1,d2           ;        * col
00A63C  mulu.w  d6,d2           ;              * A
00A63E  move.l  d2,d3
00A640  move.b  $7(a2,d7.w),d6  ; B   -> + B * col^2 * row
…
00A66E  move.b  $23(a2,d7.w),d6 ; F   -> + F
00A672  add.l   d6,d3
```

Six coefficients per table, laid out as six rows of seven bytes so that table
*t* reads `t`, `t+7`, `t+14`, `t+21`, `t+28`, `t+35`:

```
s    = A*(row² · col) + B*(col² · row) + C*(row · col) + D·row + E·col + F
code = 999 − (s mod 700)
```

| Table | A | B | C | D | E | F |
|---|--:|--:|--:|--:|--:|--:|
| A | 18 | 33 | 75 | 123 | 87 | 52 |
| B | 71 | 23 | 53 | 211 | 44 | 68 |
| C | 80 | 93 | 33 | 142 | 44 | 31 |
| D | 69 | 64 | 77 | 185 | 34 | 61 |
| E | 22 | 51 | 88 | 233 | 10 | 5 |
| F | 99 | 55 | 66 | 111 | 46 | 8 |
| G | 45 | 66 | 31 | 150 | 20 | 101 |

**The 16-bit truncation matters.** Every multiply is `MULU.W`, which
multiplies the *low words* of its operands, so each intermediate is masked to
16 bits before the next multiply. Reproduce the arithmetic in 32 bits and the
numbers come out wrong. `tools/cpcode.py` does it the 68000 way.

The routine also guards nothing: `DIVU.W` overflows if the sum reaches
700 × 65,536, in which case the 68000 leaves the destination untouched and
the code is garbage. For rows 1–50 and columns 1–17 the sum peaks well below
that, so it never fires — but it would if the card were larger.

## Which table, which cell

`0xA5C0` picks them, and seeds itself from the CIA timers:

```
00A5C4  move.l  $A600.l,d1          ; running state
00A5CA  add.b   $BFEA01.l,d2        ; CIA-B TOD
00A5D0  ror.l   #8,d2
00A5D2  add.b   $BFE901.l,d2        ; CIA-A
00A5D8  ror.l   #8,d2
00A5DA  add.b   $BFE801.l,d2        ; CIA-A
…
00A5FE  addi.w  #$1234,d1
00A608  move.l  d1,$A600.l          ; store back
00A60E  mulu.w  d0,d1
00A610  lsr.l   #8,d1
00A612  lsr.l   #8,d1               ; (state * range) >> 16
00A616  addq.l  #1,d0               ; 1..range
```

An xor-shift-ish scrambler with a `$1234` sprinkled in, seeded from the
hardware clock so the challenge differs every boot, and folded into `1..n`
by the usual multiply-and-shift.

## Verified against the card

The routine's output was checked against photographs of the printed tables.
Table A, row 2, all seventeen columns:

```
computed  326 519 580 509 306 671 904 305 974 811 516 789 930 939 816 561 874
printed   326 519 580 509 306 671 904 305 974 811 516 789 930 939 816 561 874
```

Rows 1–10 of Table A and rows 1–7 of Table G were checked the same way. Every
disagreement — five in 289 cells — is at a digit the scan renders ambiguously
(`687`/`887`, `353`/`853`, `626`/`926`), and the printed card is a very dark
photocopy. Two independently-coefficiented tables agreeing to that degree is
not a coincidence.

The row/column convention took one experiment to settle: the routine's first
argument is the printed **row** (1–50) and its second the printed **column**
letter (A–Q → 1–17). Getting them the wrong way round produces a table that
is the transpose of the card, which is exactly how it was noticed.

## Reproducing this

```
python tools/cpcode.py A            # one table
python tools/cpcode.py all          # all seven
python tools/m68k.py _work/unpacked/Speris-Options 0xA5C0 0xD0
```

`cpcode.py` reads the 42 coefficient bytes out of the decrunched overlay
rather than hard-coding them, so it is checking the disc, not a copy of it.
