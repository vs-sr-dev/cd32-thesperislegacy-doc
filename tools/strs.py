"""Printable-string extractor (no GNU strings on this host)."""
import sys, re
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
d = open(sys.argv[1], 'rb').read()
for m in re.finditer(rb'[\x20-\x7e]{%d,}' % n, d):
    print('%8X  %s' % (m.start(), m.group().decode('latin-1')))
