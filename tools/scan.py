"""The section-4 greps from the platform notes, run over one hunk executable."""
import sys, struct, re, collections
d = open(sys.argv[1], 'rb').read()
print('--- library calls: 4E AE (jsr d16(a6)) : %d' % len(re.findall(rb'\x4e\xae', d)))
off = collections.Counter()
for m in re.finditer(rb'\x4e\xae(..)', d, re.S):
    v = struct.unpack('>h', m.group(1))[0]
    off[v] += 1
print('    top offsets:', ', '.join('%d x%d' % (k, v) for k, v in off.most_common(14)))
print('--- custom-chip register writes 00 DF Fx xx :')
h = collections.Counter()
for m in re.finditer(rb'\x00\xdf([\xf0-\xff])(.)', d, re.S):
    h[0xdf0000 | (m.group(1)[0] << 8) | m.group(2)[0]] += 1
print('    %d absolute writes, %d distinct registers' % (sum(h.values()), len(h)))
REG = {0x096:'DMACON',0x09a:'INTENA',0x09c:'INTREQ',0x100:'BPLCON0',0x102:'BPLCON1',
       0x104:'BPLCON2',0x106:'BPLCON3',0x108:'BPL1MOD',0x10a:'BPL2MOD',0x1fc:'FMODE',
       0x08e:'DIWSTRT',0x090:'DIWSTOP',0x092:'DDFSTRT',0x094:'DDFSTOP',0x02e:'COPCON',
       0x080:'COP1LC',0x088:'COPJMP1',0x1dc:'BEAMCON0',0x10c:'BPLCON4',0x05a:'BLTCON1',
       0x058:'BLTCON0',0x040:'BLTCON0',0x0dff:'x'}
for k, v in sorted(h.items()):
    r = k & 0x1ff
    print('      $%06X %-9s x%d' % (k, REG.get(r, ''), v))
print('--- Akiko $00B80000 :', len(re.findall(rb'\x00\xb8\x00', d)))
for tag in (b'lowlevel.library', b'nonvolatile.library', b'graphics.library',
            b'dos.library', b'intuition.library', b'exec.library', b'cd.device',
            b'akiko', b'freeanim'):
    n = d.count(tag)
    if n: print('--- %-22s x%d' % (tag.decode(), n))
