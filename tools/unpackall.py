import os, sys
sys.path.insert(0, 'tools')
from imp import Decruncher
src, dst = '_work/root', '_work/unpacked'
ok = bad = 0
for root, d, fs in os.walk(src):
    for f in sorted(fs):
        p = os.path.join(root, f)
        b = open(p, 'rb').read()
        rel = p[len(src)+1:]
        out = os.path.join(dst, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        if b[:4] in (b'IMP!', b'ATN!'):
            try:
                dc = Decruncher(b); r = dc.run()
                open(out, 'wb').write(r)
                print('%-40s %8d -> %8d  exact=%s' % (rel.replace(os.sep,'/'), len(b), len(r), dc.ok))
                ok += 1
            except Exception as e:
                print('%-40s FAILED %s' % (rel, e)); bad += 1
        else:
            open(out, 'wb').write(b)
print('%d decrunched, %d failed' % (ok, bad))
