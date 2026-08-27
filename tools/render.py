"""Render a LEV2 level: the tile bank as a sheet, and the map itself.

Tiles are 16x16, six bitplanes, interleaved a row at a time -- the Amiga's
usual arrangement, so one 16-pixel row is six 16-bit words, one per plane,
and a tile is 192 bytes.  Colours come from the level's own 24-bit palette.
"""
import struct, sys, os
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from lev2 import parse

def palette(b, o):
    return [tuple(b[o+16+i*3: o+16+i*3+3]) for i in range(64)]

def tiles(b, o):
    n = struct.unpack_from('>H', b, o+8)[0]
    out = []
    for t in range(n):
        base = o + 26 + t*192
        px = bytearray(256)
        for y in range(16):
            row = base + y*12
            for p in range(6):
                w = struct.unpack_from('>H', b, row + p*2)[0]
                for x in range(16):
                    if w & (0x8000 >> x):
                        px[y*16+x] |= 1 << p
        out.append(px)
    return out

def sheet(tl, pal, cols=32):
    rows = (len(tl)+cols-1)//cols
    im = Image.new('RGB', (cols*16, rows*16))
    for i, t in enumerate(tl):
        ti = Image.new('RGB', (16,16))
        ti.putdata([pal[c] for c in t])
        im.paste(ti, ((i%cols)*16, (i//cols)*16))
    return im

def levelmap(b, h, tl, pal):
    m = h['offs'][1]
    w, _, ht = struct.unpack_from('>HHH', b, m+10)
    im = Image.new('RGB', (w*16, ht*16))
    for y in range(ht):
        for x in range(w):
            i = struct.unpack_from('>H', b, m+16+(y*w+x)*2)[0]
            if i < len(tl):
                ti = Image.new('RGB', (16,16)); ti.putdata([pal[c] for c in tl[i]])
                im.paste(ti, (x*16, y*16))
    return im

if __name__ == '__main__':
    p = sys.argv[1]
    b = open(p, 'rb').read(); h = parse(b)
    pal = palette(b, h['offs'][0]); tl = tiles(b, h['offs'][2])
    stem = os.path.basename(p).split('.')[0]
    sheet(tl, pal).save('_work/%s_tiles.png' % stem)
    levelmap(b, h, tl, pal).save('_work/%s_map.png' % stem)
    print('%s: %d tiles -> _work/%s_tiles.png, map -> _work/%s_map.png' % (stem, len(tl), stem, stem))
