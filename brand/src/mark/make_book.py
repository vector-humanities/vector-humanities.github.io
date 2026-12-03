# VH in a cube: the cube as a book opened to a right angle (V and H on the covers, the front edge the spine),
# its pages fanning from the spine as vectors, and the rest of the cube a frame of vector space. Ink only.
# Writes vh-4a.svg (pages), vh-4b.svg (pages with a vermilion origin), vh-4c.svg (open book inside the cube).
import math

Fb, Ft, Lb, Lt, Rb, Rt, Bt, Bb = (50, 95), (50, 41), (7, 77), (7, 23), (93, 77), (93, 23), (50, 5), (50, 59)
V = [(0.08, 0.88), (0.34, 0.88), (0.545, 0.33), (0.72, 0.88), (0.84, 0.88), (0.53, 0.1), (0.42, 0.1)]
H = [(0.13, 0.12), (0.33, 0.12), (0.33, 0.46), (0.67, 0.46), (0.67, 0.12), (0.87, 0.12), (0.87, 0.88), (0.67, 0.88),
     (0.67, 0.545), (0.33, 0.545), (0.33, 0.88), (0.13, 0.88)]

def f(x): return ('%.2f' % x).rstrip('0').rstrip('.')
def pts(P): return ' '.join(f(x) + ',' + f(y) for x, y in P)
def face(o, a, b):
    eu = (a[0] - o[0], a[1] - o[1]); ev = (b[0] - o[0], b[1] - o[1])
    return lambda P: [(o[0] + u * eu[0] + v * ev[0], o[1] + u * eu[1] + v * ev[1]) for u, v in P]
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def line(a, b, var, w, dash=''):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(%s)" stroke-width="%s" stroke-linecap="round"%s/>' % (f(a[0]), f(a[1]), f(b[0]), f(b[1]), var, w, d)
def arrow(a, b, var, w, head=3.2):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - head * math.cos(ang - 0.42), b[1] - head * math.sin(ang - 0.42))
    p2 = (b[0] - head * math.cos(ang + 0.42), b[1] - head * math.sin(ang + 0.42))
    return line(a, b, var, w) + '<polyline points="%s" fill="none" style="stroke:var(%s)" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>' % (pts([p1, b, p2]), var, w)

STYLE = ('<style>.vh{--ink:#121212;--grey:#8c8c8c;--frame:#c2c2c2;--ver:#e8452a}'
         '@media (prefers-color-scheme:dark){.vh{--ink:#f2f1ec;--grey:#8f8f8a;--frame:#55554f;--ver:#ff7a5c}}'
         ':root[data-theme="dark"] .vh{--ink:#f2f1ec;--grey:#8f8f8a;--frame:#55554f;--ver:#ff7a5c}</style>')

def svg(name, title, body):
    open(name, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" class="vh" viewBox="0 0 100 100">' + STYLE +
                          '<title>%s</title>' % title + body + '</svg>')

def pages(origin_dot):
    b = ''
    # the frame of the space: the cube's hidden edges and its top, dashed
    for a, c in ((Bb, Bt), (Bb, Lb), (Bb, Rb), (Lt, Bt), (Bt, Rt)):
        b += line(a, c, '--frame', 0.8, '1.6 2.2')
    # the pages, fanning from the top of the spine to the far edges; every other one a vector with its head
    targets = [lerp(Lt, Bt, t) for t in (0.18, 0.42, 0.66, 0.9)] + [lerp(Bt, Rt, t) for t in (0.1, 0.34, 0.58, 0.82)]
    for k, t in enumerate(targets):
        tip = lerp(Ft, t, 0.86)
        b += arrow(Ft, tip, '--grey', 0.85, 2.6) if k % 2 == 0 else line(Ft, tip, '--grey', 0.7)
    # the two covers, with the spine at the front
    for a, c in ((Fb, Lb), (Fb, Rb), (Lb, Lt), (Rb, Rt), (Ft, Lt), (Ft, Rt)):
        b += line(a, c, '--ink', 1.5)
    b += line(Fb, Ft, '--ink', 2.4)
    left = face(Lb, Fb, Lt); right = face(Fb, Rb, Ft)
    b += '<polygon points="%s" style="fill:var(--ink)"/>' % pts(left(V))
    b += '<polygon points="%s" style="fill:var(--ink)"/>' % pts(right(H))
    if origin_dot:
        b += '<circle cx="%s" cy="%s" r="2.4" style="fill:var(--ver)"/>' % (f(Ft[0]), f(Ft[1]))
    return b

svg('vh-4a.svg', 'VH, a book in vector space: covers V and H, pages as vectors from the spine', pages(False))
svg('vh-4b.svg', 'VH, a book in vector space, with a vermilion origin', pages(True))

# 4c: the book open inside the cube, V and H on facing pages, the gutter at the back edge;
# the cube's front edges are the axes of the space, drawn from the front corner as vectors
b = ''
for a, c in ((Ft, Lt), (Ft, Rt), (Lt, Bt), (Bt, Rt)):
    b += line(a, c, '--frame', 0.8, '1.6 2.2')
back_l = face(Lb, Bb, Lt); back_r = face(Bb, Rb, Bt)
# the pages' outlines, the tops bowed a little
def bowed(a, c, lift):
    m = lerp(a, c, 0.5)
    return '<path d="M%s,%s Q%s,%s %s,%s" fill="none" style="stroke:var(--ink)" stroke-width="1.3" stroke-linecap="round"/>' % (
        f(a[0]), f(a[1]), f(m[0]), f(m[1] - lift), f(c[0]), f(c[1]))
b += line(Lb, Lt, '--ink', 1.3) + line(Rb, Rt, '--ink', 1.3) + line(Lb, Bb, '--ink', 1.3) + line(Bb, Rb, '--ink', 1.3)
b += bowed(Lt, Bt, 4) + bowed(Bt, Rt, 4)
b += line(Bb, Bt, '--ink', 2.0)
b += '<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_l(V))
b += '<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_r(H))
b += arrow(Fb, lerp(Fb, Lb, 1.02), '--grey', 0.9, 3) + arrow(Fb, lerp(Fb, Rb, 1.02), '--grey', 0.9, 3) + arrow(Fb, Ft, '--grey', 0.9, 3)
svg('vh-4c.svg', 'VH, an open book inside a cube of vector space', b)
print('ok')

# 4d / 4e: the open book inside the cube, its pages fanning as vectors from the foot of the gutter across the floor
def open_book(origin_dot):
    b = ''
    for a, c in ((Ft, Lt), (Ft, Rt), (Fb, Ft), (Fb, Lb), (Fb, Rb)):
        b += line(a, c, '--frame', 0.8, '1.6 2.2')
    targets = [lerp(Lb, Fb, t) for t in (0.18, 0.42, 0.66, 0.9)] + [lerp(Fb, Rb, t) for t in (0.1, 0.34, 0.58, 0.82)]
    for k, t in enumerate(targets):
        tip = lerp(Bb, t, 0.86)
        b += arrow(Bb, tip, '--grey', 0.85, 2.6) if k % 2 == 0 else line(Bb, tip, '--grey', 0.7)
    b += line(Lb, Lt, '--ink', 1.3) + line(Rb, Rt, '--ink', 1.3) + line(Lb, Bb, '--ink', 1.3) + line(Bb, Rb, '--ink', 1.3)
    b += bowed(Lt, Bt, 4) + bowed(Bt, Rt, 4)
    b += line(Bb, Bt, '--ink', 2.0)
    b += '<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_l(V))
    b += '<polygon points="%s" style="fill:var(--ink)"/>' % pts(back_r(H))
    if origin_dot:
        b += '<circle cx="%s" cy="%s" r="2.4" style="fill:var(--ver)"/>' % (f(Bb[0]), f(Bb[1]))
    return b

svg('vh-4d.svg', 'VH, an open book inside a cube of vector space, its pages fanning as vectors', open_book(False))
svg('vh-4e.svg', 'VH, an open book inside a cube of vector space, with a vermilion origin', open_book(True))
print('4d 4e')
