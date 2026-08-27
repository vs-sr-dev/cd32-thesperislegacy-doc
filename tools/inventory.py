"""Write notes/file-inventory.md: every file on the data track, with hashes."""
import sys, os, glob, struct, hashlib
sys.path.insert(0, 'tools')
from isofs import Iso

iso = Iso(sys.argv[1] if len(sys.argv) > 1 else glob.glob('*.iso')[0])
rows = []
for e in iso.walk():
    if e.is_dir:
        continue
    d = iso.read(e)
    imp = d[:4] in (b'IMP!', b'ATN!')
    orig = struct.unpack_from('>I', d, 4)[0] if imp else e.size
    kind = ('hunk executable' if d[:4] == b'\0\0\x03\xf3' else
            'IMP! crunched'   if imp else 'data')
    rows.append((e.path.split(';')[0], e.lba, e.size, orig, kind,
                 hashlib.sha1(d).hexdigest()))

with open('notes/file-inventory.md', 'w', encoding='utf-8', newline='\n') as o:
    o.write('# File inventory\n\n'
            'Every file on the data track, in on-disc order: where it starts, what it\n'
            'weighs on the disc, what it weighs unpacked, what it is, and its SHA-1.\n'
            'Sizes are of the file as stored; the unpacked column is blank where the\n'
            'two are the same.\n\n')
    o.write('| Path | LBA | On disc | Unpacked | Kind | SHA-1 |\n|---|--:|--:|--:|---|---|\n')
    for p, l, s, u, k, h in rows:
        o.write('| `%s` | %d | %s | %s | %s | `%s` |\n'
                % (p, l, format(s, ','), format(u, ',') if u != s else '', k, h))
    o.write('\n**%d files**, %s bytes on the disc, %s bytes unpacked.\n'
            % (len(rows), format(sum(r[2] for r in rows), ','),
               format(sum(r[3] for r in rows), ',')))
print('%d files' % len(rows))
