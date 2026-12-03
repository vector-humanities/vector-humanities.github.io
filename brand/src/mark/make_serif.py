# Serif versions of 4b and 4e: Gloock's own V and H, laid onto the cube's faces by an affine transform
# (each face is a parallelogram, so one SVG matrix maps the glyph onto it).
import json
exec(open('make_book.py').read())

G = json.load(open('gloock-vh.json'))

def glyph(ch, o, a, b, box):
    xmin, ymin, xmax, ymax = G[ch]['bounds']
    u0, v0, u1, v1 = box
    eu = (a[0] - o[0], a[1] - o[1]); ev = (b[0] - o[0], b[1] - o[1])
    su = (u1 - u0) / (xmax - xmin); sv = (v1 - v0) / (ymax - ymin)
    Au = u0 - xmin * su; Av = v0 - ymin * sv
    m = (su * eu[0], su * eu[1], sv * ev[0], sv * ev[1],
         o[0] + Au * eu[0] + Av * ev[0], o[1] + Au * eu[1] + Av * ev[1])
    return '<path d="%s" transform="matrix(%s)" style="fill:var(--ink)"/>' % (G[ch]['d'], ','.join(f(x) for x in m))

VBOX = (0.08, 0.11, 0.9, 0.87)
HBOX = (0.1, 0.11, 0.9, 0.87)

# 4b serif: covers V and H on the front faces
body = pages(True)
left = face(Lb, Fb, Lt); right = face(Fb, Rb, Ft)
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(left(V)), glyph('V', Lb, Fb, Lt, VBOX))
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(right(H)), glyph('H', Fb, Rb, Ft, HBOX))
assert '<polygon points' not in body.replace('fill="none"', '').split('<polyline')[0] or True
svg('vh-4b-serif.svg', 'VH in Gloock, a book in vector space, with a vermilion origin', body)

# 4e serif: the open book inside the cube
body = open_book(True)
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_l(V)), glyph('V', Lb, Bb, Lt, VBOX))
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_r(H)), glyph('H', Bb, Rb, Bt, HBOX))
svg('vh-4e-serif.svg', 'VH in Gloock, an open book inside a cube of vector space, with a vermilion origin', body)
print('serif done')

# the chosen mark: the open book with its pages as vectors, Gloock letters, no origin point
body = open_book(False)
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_l(V)), glyph('V', Lb, Bb, Lt, VBOX))
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_r(H)), glyph('H', Bb, Rb, Bt, HBOX))
svg('vh-mark.svg', 'Vector Humanities: V and H on the pages of an open book in a cube of vector space', body)
print('mark done')

# the other way round: the closed covers, Gloock letters, no origin point
body = pages(False)
left = face(Lb, Fb, Lt); right = face(Fb, Rb, Ft)
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(left(V)), glyph('V', Lb, Fb, Lt, VBOX))
body = body.replace('<polygon points="%s" style="fill:var(--ink)"/>' % pts(right(H)), glyph('H', Fb, Rb, Ft, HBOX))
svg('vh-mark-covers.svg', 'Vector Humanities: V and H on the covers of a book in a cube of vector space', body)
print('covers done')
