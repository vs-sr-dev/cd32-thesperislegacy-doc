"""Disassemble a range of a hunk executable; skips undecodable words rather
than stopping at the first one, which matters in code interleaved with data."""
import sys
from capstone import Cs, CS_ARCH_M68K, CS_MODE_M68K_000, CS_MODE_BIG_ENDIAN

path, start = sys.argv[1], int(sys.argv[2], 0)
n = int(sys.argv[3], 0) if len(sys.argv) > 3 else 256
d = open(path, 'rb').read()[start:start+n]
md = Cs(CS_ARCH_M68K, CS_MODE_BIG_ENDIAN | CS_MODE_M68K_000)
md.skipdata = True
md.skipdata_setup = ('dc.w', None, None)
for i in md.disasm(d, start):
    print('%06X  %-20s %-9s %s' % (i.address, i.bytes.hex(), i.mnemonic, i.op_str))
