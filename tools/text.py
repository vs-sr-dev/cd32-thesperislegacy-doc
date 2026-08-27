"""Pull the fixed-width dialogue out of a decrunched *-Text.Bin module.

Each file is an AmigaDOS hunk module -- data wrapped in executable format so
the linker would relocate its pointer tables -- and the strings inside are
laid out as runs of 30-character lines, space-padded, NUL-terminated.
"""
import re, sys, os
def strings(b, minlen=20):
    out = []
    for m in re.finditer(rb'[\x20-\x7e]{%d,}' % minlen, b):
        s = m.group().decode('latin-1')
        out.append((m.start(), s))
    return out
def wrap(s, n=30):
    return [s[i:i+n].rstrip() for i in range(0, len(s), n)]
if __name__ == '__main__':
    for f in sorted(os.listdir('_work/unpacked/Text/Binary')):
        b = open('_work/unpacked/Text/Binary/' + f, 'rb').read()
        ss = strings(b)
        print('\n## %s  (%d strings)\n' % (f, len(ss)))
        for off, s in ss:
            print('`0x%04X`' % off)
            for line in wrap(s):
                if line: print('> %s' % line)
            print()
