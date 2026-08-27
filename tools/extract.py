"""Extract every file from the data track into _work/root, preserving paths."""
import os, sys, hashlib
from isofs import Iso

iso = Iso(sys.argv[1])
out = sys.argv[2] if len(sys.argv) > 2 else '_work/root'
nf = nd = 0
for e in iso.walk():
    p = os.path.join(out, e.path.lstrip('/').split(';')[0])
    if e.is_dir:
        os.makedirs(p, exist_ok=True); nd += 1
    else:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(iso.read(e)); nf += 1
print('%d files, %d directories -> %s' % (nf, nd, out))
