#!/usr/bin/env python3
"""Programmsymbol von Dame: ein weisser Stein und eine rote Dame mit Krone
auf dem Brett. Benutzt die Zeichenfunktionen aus make_sprites.py.

Erzeugt Dame/dmicon.goh (64x40, 48x30, 32x20, 15x15 - 4 Bit mit Maske),
icon/dame-64x40.pcx zum Nachbearbeiten im Icon-Editor und icon/vorschau.png.
Aufruf: python3 tools/make_icon.py
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
import numpy as np
from PIL import Image
import make_sprites as m

E = [tuple(v/255 for v in c) for c in m.EGA]
BLACK, RED, LRED, BROWN, LGREY, DGREY, YEL, WHITE, LBLUE = (E[i] for i in (0, 4, 12, 6, 7, 8, 14, 15, 9))

def disc(g, x, y, s, top, side, ring):
    """dicke Scheibe, Radius s"""
    t = s*.42; ry = s*.62
    g.ell(x, y+t, s, ry, side, BLACK, 1.1); g.poly([(x-s,y),(x+s,y),(x+s,y+t),(x-s,y+t)], side, BLACK, 1.1)
    g.ell(x, y+t-.4, s-.2, ry, side, None); g.ell(x, y, s, ry, top, BLACK, 1.1)
    g.c.new_path(); g.ell(x, y, s*.62, ry*.6, None, ring, 1.3)
def crown(g, x, y, s):
    g.poly([(x-s,y),(x-s*1.15,y-s*1.05),(x-s*.5,y-s*.5),(x,y-s*1.35),(x+s*.5,y-s*.5),(x+s*1.15,y-s*1.05),(x+s,y)], YEL, BLACK, 1.1)
    g.poly([(x-s*.8,y-s*.2),(x+s*.8,y-s*.2)], None, LRED, 1.2, False)

def icon(w, h):
    if w == 15:                                     # Werkzeug: nur die Dame
        g = m.C(15, 15, 0, 0, 8); disc(g, 7.5, 9.3, 5.8, LRED, RED, YEL); crown(g, 7.5, 8, 3.4)
    else:
        g = m.C(64, 40, 0, 0, h/5)
        for r in range(2):                          # vier Felder in Schraegsicht
            for c in range(4):
                x = lambda v, q: 32+(v-2)*(13+q*2.2)
                y0, y1 = 14+r*11, 25+r*11
                g.poly([(x(c,r),y0),(x(c+1,r),y0),(x(c+1,r+1),y1),(x(c,r+1),y1)], BROWN if (r+c) & 1 else YEL, None)
        g.poly([(32-26,14),(32+26,14),(32+34.8*.89,36),(32-34.8*.89,36)], None, BLACK, 1.2)
        g.poly([(32-31,36),(32+31,36),(32+31,39),(32-31,39)], BROWN, BLACK, .8)
        disc(g, 18, 25, 10.5, WHITE, LGREY, DGREY); disc(g, 44, 21, 11.5, LRED, RED, YEL); crown(g, 44, 17.5, 7)
    rgb, al = g.rgba(); d = ((rgb[..., None, :]-np.array(m.EGA, float)[None, None])**2).sum(3)
    return np.where(al >= .5, d.argmin(2), -1)

def raw(p):
    """unkomprimiertes 4-Bit-Bitmap mit Maske, je Zeile Maske und Punkte"""
    out = []; h, w = p.shape
    for r in p:
        out += [int(''.join('1' if v >= 0 else '0' for v in r[x:x+8]).ljust(8, '0'), 2) for x in range(0, w, 8)]
        v = [max(int(q), 0) for q in r]+[0]*(w & 1); out += [v[i] << 4 | v[i+1] for i in range(0, len(v), 2)]
    return out

root = Path(__file__).resolve().parent.parent
out = ['/* Erzeugt von tools/make_icon.py - Dame-Symbol (Stein und Dame) */\n\n']; pics = []
for name, size, style, w, h in (('DMLargeIconMoniker', 'large', 'icon', 64, 40), ('DMSmallIconMoniker', 'standard', 'icon', 48, 30),
                                ('DMTinyIconMoniker', 'tiny', 'icon', 32, 20), ('DMMiniIconMoniker', 'tiny', 'tool', 15, 15)):
    p = icon(w, h); assert p.shape == (h, w), p.shape; pics.append(p); d = raw(p)
    out.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n    color = color4;\n'
               '    cachedSize = %d, %d;\n    gstring {\n\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
               '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d)+6, w, h,
               ',\n'.join('\t\t'+', '.join('0x%02x' % v for v in d[i:i+16]) for i in range(0, len(d), 16))))
(root/'Dame/dmicon.goh').write_text(''.join(out), newline='\n')
im = Image.fromarray(np.where(pics[0] < 0, 15, pics[0]).astype(np.uint8), 'P'); im.putpalette(sum(map(list, m.EGA), [])+[0]*720)
im.save(root/'icon/dame-64x40.pcx')
sheet = Image.new('RGB', (840, 176), (170, 170, 170)); x = 8
for p in pics:
    a = np.array(m.EGA, np.uint8)[np.maximum(p, 0)]; a[p < 0] = 170
    i = Image.fromarray(a).resize((p.shape[1]*4, p.shape[0]*4), 0); sheet.paste(i, (x, 8)); x += i.width+20
sheet.crop((0, 0, x, 176)).save(root/'icon/vorschau.png')
