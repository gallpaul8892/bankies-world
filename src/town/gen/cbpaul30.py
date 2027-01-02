
# ================================================= Stevenson Street, Dalmuir Bowling Club, the Park Road corner and St Stephen's, 2 January (exec'd after cbpaul29.py)
_C3 = cbtown.cblooks.P
def c3(h, k=1.): return tuple(k * v for v in _C3(h)[0])
# ---- walls and windows that are not square: a wall with any top edge, and openings whose heads come to a point
def strip30(c, F, top, holes, mat=None, col=None, d=0., dens=6, dirt=.45, v0=0.):
    """the wall of a frame up to the line `top` (points along it), less some openings (u0, u1, foot, head line)"""
    at = lambda l, u: float(np.interp(u, [p[0] for p in l], [p[1] for p in l])); us = sorted({round(float(u), 4) for u in [p[0] for p in top] + [q for h in holes for q in (h[0], h[1], *[p[0] for p in h[3]])]}); mat, col = mat or F.mat, col or F.col
    for a, b in zip(us, us[1:]):
        m = (a + b) / 2; lo = (v0, v0)
        for h in sorted((h for h in holes if h[0] < m < h[1]), key=lambda h: h[2]) + [None]:
            hi = (h[2], h[2]) if h else (at(top, a), at(top, b))
            if max(hi[0] - lo[0], hi[1] - lo[1]) > .01: q = [(a, lo[0]), (b, lo[1]), (b, hi[1]), (a, hi[0])]; q = [p for i, p in enumerate(q) if math.dist(p, q[i - 1]) > 1e-3]; len(q) > 2 and c.w.poly(mat, [F.P(*p, d) for p in q], col, dirt=dirt, dens=dens, off=F.off)
            if h: lo = (at(h[3], a), at(h[3], b))
def pent30(u, w, v, h, pk, tw=0.):
    """an opening with a pointed head: middle, width, foot, height to the shoulders, the point above them, width of a flat top"""
    a, b = u - w / 2, u + w / 2; return (a, b, v, [(a, v + h)] + ([(u, v + h + pk)] if tw <= 0 else [(u - tw / 2, v + h + pk), (u + tw / 2, v + h + pk)]) + [(b, v + h)])
def pane30(c, F, h, nx, ny, dep=.25, fr=(.52, .52, .50), k=.07, lit=.0, gl=(.055, .060, .068), sill=(.36, .31, .24), rev=None, lc=WRM):
    """glass in such an opening: the reveals, the panes, and bars up and across"""
    W = c.w; P = F.P; a, b, v, hd = h; rv = rev or tuple(.86 * x for x in F.col); at = lambda u: float(np.interp(u, [p[0] for p in hd], [p[1] for p in hd])); A = SG['inight']; uv0 = (A[0] + (A[2] - A[0]) * .5, A[1] + (A[3] - A[1]) * .35); em = tuple(lit * x for x in lc) if NIGHT else (0, 0, 0)
    ed = [(a, v)] + hd + [(b, v)]
    for p, q in zip(ed, ed[1:]): W.poly(F.mat, [P(*p, -dep), P(*p, 0), P(*q, 0), P(*q, -dep)], rv, dirt=.3, dens=5, two=True)
    F.box('plain', a - .06, b + .06, v - .12, v, -dep, .08, sill, .5, 'flrtu', dens=6); us = sorted({a, b, *[p[0] for p in hd], *[a + (b - a) * i / nx for i in range(1, nx)]})
    for p, q in zip(us, us[1:]): W.poly('trim', [P(p, v, -dep - .03), P(q, v, -dep - .03), P(q, at(q), -dep - .03), P(p, at(p), -dep - .03)], gl, dens=5); z = [P(p, v, -dep), P(q, v, -dep), P(q, at(q), -dep), P(p, at(p), -dep)]; W.poly('glass', z, em, uv=[uv0] * 4, dens=6)
    for i in range(nx + 1): x = a + (b - a) * i / nx; x = min(max(x, a + k / 2), b - k / 2); F.box('trim', x - k / 2, x + k / 2, v, at(x) - .01, -dep - .02, -dep + .05, fr, .2, 'flr', dens=4, occ=False)
    tp = max(p[1] for p in hd); sh = hd[0][1]
    for j in range(ny + 1):
        y = v + (tp - v) * j / ny if j < ny else None
        if y is None: break
        w0, w1 = a, b
        if y > sh: w0 = float(np.interp(y, [p[1] for p in hd if p[0] <= (a + b) / 2], [p[0] for p in hd if p[0] <= (a + b) / 2])); w1 = a + b - w0
        F.box('trim', w0, w1, y - k / 2, y + k / 2, -dep - .02, -dep + .05, fr, .2, 'ftu', dens=4, occ=False)
    for p, q in zip(hd, hd[1:]): W.cyl('trim', P(*p, -dep + .03), P(*q, -dep + .03), k * .6 * S, k * .6 * S, fr, 4, dens=3)
    if NIGHT and max(em) > .03: W.emit.append((np.array([P(a, v, .02), P(b, v, .02), P(b, sh, .02), P(a, sh, .02)]), F.N, tuple(.6 * x for x in em)))
class Taper30(Frame):
    """a wall that leans in: narrower at the top than at the foot"""
    def __init__(s, w, p0, p1, y, h, mat, col, tap, inset, dirt=.5, dens=6): s.tap, s.ins, s.Ht = tap, inset, h; s.W = np.linalg.norm(np.array(p1) - np.array(p0)) / S; Frame.__init__(s, w, p0, p1, y, h, mat, col, dirt, dens)
    def P(s, u, v, d=0): k = 1 - s.tap * v / s.Ht; return s.O + s.U * (((u - s.W / 2) * k + s.W / 2) * S) + Y * v * S + s.N * ((d - s.ins * v / s.Ht) * S)
def turn30(c, deg):
    """swing a building's own axes a little, to lie along its walls"""
    t = math.radians(deg); d = np.array(c.b['d'], float); return reface(c, (d[0] * math.cos(t) - d[1] * math.sin(t), d[0] * math.sin(t) + d[1] * math.cos(t)))
# ---- St Stephen's: a long brown brick church of the fifties, its front drawn in under a prow of a roof, a wing with one great window towards the avenue, and the tall tapering bell tower with its green cap
def l_steph30(c):
    turn30(c, -5.3); c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = min(q[2] for q in c.b['seg']); yb = y + KH; BR, DK, RF, WT, CU = (.262, .158, .088), (.060, .048, .040), (.082, .086, .096), (.50, .50, .48), (.215, .375, .305); H, RS = 11.6, 3.3; lo = 1.1; up3 = lambda p, h: np.array([p[0], yb + h * S, p[1]]); at = lambda a, t, h: up3(c.pt(a, t), h)
    T0, T1, A0, A1 = -5.0, 4.5, -17.5, 23.3; TM = (T0 + T1) / 2; X0, X1 = -14.7, -1.5; XM_ = (X0 + X1) / 2; N1, S1 = 12.4, -9.4; base = lambda F: F.zone(0, 0, F.W, lo + .5, 'brick', tuple(.72 * v for v in BR))
    def wall(a, b, h, mat='brick', col=BR): F = Frame(W, np.array(c.pt(*a)), np.array(c.pt(*b)), yb - lo * S, h + lo, mat, col, .5, 6); F.lo = lo; return F
    def done(F, top=None, holes=()): strip30(c, F, top or [(0, F.H), (F.W, F.H)], list(holes)); n = max(2, int(F.W / 1.5)); g = [hgt.h1(*F.P(F.W * i / n, 0, .06)[[0, 2]]) + KH for i in range(n + 1)]; dd = (F.P(0, 0)[1] - min(g)) / S; dd > -.04 and F.q(F.mat, 0, -dd - .35, F.W, .01, 0, F.col, .8, dens=4)
    # the nave's long walls: four tall pointed windows, and a low strip with small ones in front of them on the avenue side
    F = wall((X1, T1), (A1 - 1.0, T1), H); hs = [pent30(x, 1.55, lo + 5.0, 4.5, .95) for x in (2.0, 4.95, 7.9, 10.85)]; done(F, holes=hs); [pane30(c, F, h, 3, 7, lit=.5, fr=WT) for h in hs]; pipe(c, F, .5, lo + 3.2, lo + H - .2, (.05, .05, .05))
    F = wall((A1 - 1.0, T0), (X1, T0), H); hs = [pent30(x, 1.55, lo + 5.0, 4.5, .95) for x in (6.6, 10.0, 13.4, 16.8, 20.2)]; done(F, holes=hs); [pane30(c, F, h, 3, 7, lit=.5, fr=WT) for h in hs]
    F = wall((X1, T1 + 1.45), (10.3, T1 + 1.45), 3.15); [F.holes.append(h) for h in ()]; base(F); [window(c, F, x - .78, lo + 1.5, 1.56, .95, 'win2', 'stair', UP, BR) for x in (1.3, 3.9, 6.5, 9.1)]; F.finish(); W.poly('felt', up_([at(X1, T1, 3.35), at(10.3, T1, 3.35), at(10.3, T1 + 1.6, 3.12), at(X1, T1 + 1.6, 3.12)]), (.10, .10, .105), dens=4); F.box('trim', 0, F.W, lo + 3.0, lo + 3.2, 0, .1, (.10, .095, .09), .3, 'flrtu', dens=5)
    # the front to Park Road: two leaning brick cheeks, a great window sunk between them over brown glass doors, the roof jutting out to a point above
    F = wall((A1, T1), (A1, T0), H); L = F.W; rise = [(0, lo + H), (L / 2, lo + H + RS), (L, lo + H)]; hp = pent30(L / 2, 4.7, lo + .05, 11.6, 1.5); done(F, rise, [hp]); dp = 1.25; G = Frame(W, F.P(hp[0], 0, -dp)[[0, 2]], F.P(hp[1], 0, -dp)[[0, 2]], F.P(0, 0, 0)[1], lo + 13.3, 'brick', DK, .3, 6); G.lo = lo
    for p, q in zip([(hp[0], lo)] + hp[3], hp[3] + [(hp[1], lo)]): W.poly('brick', [F.P(*p, -dp), F.P(*p, 0), F.P(*q, 0), F.P(*q, -dp)], tuple(.9 * v for v in BR), dirt=.35, dens=6, two=True)
    wn = (0.14, G.W - .14, lo + 4.25, [(0.14, hp[3][0][1] - .1), (G.W / 2, hp[3][1][1] - .12), (G.W - .14, hp[3][-1][1] - .1)]); strip30(c, G, [(0, hp[3][0][1]), (G.W / 2, hp[3][1][1]), (G.W, hp[3][-1][1])], [(0.1, G.W - .1, lo + .08, [(0.1, lo + 2.95), (G.W - .1, lo + 2.95)]), wn], dirt=.3); pane30(c, G, wn, 6, 9, .06, WT, .075, .8, rev=DK); glaze(c, G, .1, lo + .08, G.W - .2, 2.87, 6, 'inight', .6, (.11, .045, .028), .08, door=2, rail=1.0, mul=.11, lc=WRM); G.box('trim', 0, G.W, lo + 2.95, lo + 3.25, 0, .55, (.13, .065, .042), .3, 'flrtu', dens=6); G.box('plain', -.0, G.W, lo + 3.25, lo + 4.2, 0, .12, (.24, .15, .10), .3, 'flrt', dens=6)
    W.poly('plain', up_([F.P(hp[0] - .8, lo + .03, .0), F.P(hp[1] + .8, lo + .03, .0), F.P(hp[1] + .8, lo + .03, 1.6), F.P(hp[0] - .8, lo + .03, 1.6)]), (.33, .31, .28), dirt=.4, dens=5); F.box('plain', hp[0] - .8, hp[1] + .8, lo - .5, lo + .03, 0, 1.6, (.33, .31, .28), .5, 'flr', dens=4); W.poly('plain', up_([F.P(hp[0], lo + .03, -dp), F.P(hp[1], lo + .03, -dp), F.P(hp[1], lo + .03, 0), F.P(hp[0], lo + .03, 0)]), (.30, .28, .25), dens=5)
    # the roofs: nave, prow, the two wings
    ov, ro = .55, H + RS; el = H - ov * RS / (T1 - TM)
    for sg, te in ((1, T1 + ov), (-1, T0 - ov)):
        q = [at(A0 - .2, te, el), at(A1 + .35, te, el), at(A1 + 2.3, TM, ro + .06), at(A0 - .2, TM, ro + .06)]; W.poly('slate', up_(q), RF, dirt=.45, dens=4, two=False); W.poly('trim', [p - Y * .09 * S for p in up_(q)[::-1]], (.050, .046, .044), dens=3); W.poly('trim', [q[1] - Y * .30 * S, q[2] - Y * .34 * S, q[2], q[1]], (.055, .050, .050), dens=5, two=True); W.poly('trim', [q[0] - Y * .2 * S, q[1] - Y * .2 * S, q[1], q[0]], (.055, .052, .052), dens=4, two=True)
    W.cyl('tile', at(A0 - .2, TM, ro + .08), at(A1 + 2.3, TM, ro + .08), .12 * S, .12 * S, (.12, .12, .125), 5, dens=3)
    for te, t_in in ((N1, TM), (S1, TM)):
        sg = 1 if te > 0 else -1; oe = te + sg * .45; rw = RS - .15
        for xa in (X0 - .45, X1 + .45): ea = H - .45 * rw / (X1 - XM_); W.poly('slate', up_([at(xa, t_in, ea), at(xa, oe, ea), at(XM_, oe, H + rw), at(XM_, t_in, H + rw)]), RF, dirt=.45, dens=4, two=True); W.poly('trim', [at(xa, oe, ea - .28), at(XM_, oe, H + rw - .28), at(XM_, oe, H + rw), at(xa, oe, ea)], (.055, .050, .050), dens=5, two=True)
        W.cyl('tile', at(XM_, TM, H + rw + .03), at(XM_, oe, H + rw + .03), .12 * S, .12 * S, (.12, .12, .125), 5, dens=3)
        F = wall((X0, te), (X1, te), H) if sg > 0 else wall((X1, te), (X0, te), H); L = F.W; tp = [(0, lo + H), (L / 2, lo + H + rw), (L, lo + H)]; w_ = pent30(L / 2, 5.6 if sg > 0 else 3.6, lo + 3.0, 5.9, 1.9, 1.6 if sg > 0 else 1.1); done(F, tp, [w_]); pane30(c, F, w_, 6, 9, .35, WT, .08, .8)
        for xx, o in ((X1, 1), (X0, -1)): a, b = ((xx, te), (xx, T1 if sg > 0 else T0)); F = wall(a, b, H) if (o > 0) == (sg > 0) else wall(b, a, H); done(F)
    F = wall((A0, T0), (A0, T1), H); done(F, [(0, lo + H), (F.W / 2, lo + H + RS), (F.W, lo + H)])
    for t, o in ((T1, 1), (T0, -1)): a, b = (A0, t), (X0, t); F = wall(a, b, H) if o > 0 else wall(b, a, H); done(F)
    # the sacristy and halls round the back, one low storey under flat roofs
    for R, h in (((X0 - .3, X1, -14.0, S1), 4.3), ((-22.9, A0, -8.4, 6.4), 4.6), ((X1, 15.5, -7.4, T0), 3.2)):
        f, _, l2 = c.box4(*R, h, 'brick', BR, dens=(5, 5, 5, 5), y=y); [(q.zone(0, 0, q.W, l2 + .45, 'brick', tuple(.72 * v for v in BR)), [window(c, q, q.W * (i + .5) / k - .75, l2 + 1.3, 1.5, 1.2, 'win2', 'stair', UP, BR) for k in [max(1, int(q.W / 3.2))] for i in range(k)]) for q in f]; fin(f); flat(c, f, l2 + h - .05, .22, (.12, .115, .11), over=.12)
    # the link to the tower, slated down towards the front, with the side door under it
    f, _, l2 = c.box4(10.3, 18.6, T1, 9.7, 3.0, 'brick', BR, dens=(6, 6, 5, 5), y=y); base(f[0]); E_ = f[1]; slabdoor(c, E_, E_.W * .5 - .8, l2 + .1, 1.6, 2.15, (.10, .045, .03), 2, .3, 0); [window(c, f[0], f[0].W - 1.9, l2 + 1.2, 1.2, 1.1, 'win2', 'stair', UP, BR)]; fin(f); W.poly('slate', up_([at(10.2, T1, 5.7), at(10.2, 9.9, 5.7), at(19.1, 9.9, 2.85), at(19.1, T1, 2.85)]), RF, dirt=.45, dens=5, two=True); W.poly('trim', [at(19.1, T1, 2.66), at(19.1, 9.9, 2.66), at(19.1, 9.9, 2.86), at(19.1, T1, 2.86)], (.06, .055, .055), dens=5, two=True)
    for t, o in ((9.7, 1),): a, b = at(10.3, t, 3.0), at(18.6, t, 3.0); W.poly('brick', [a, b, at(10.3, t, 5.65)], BR, dirt=.4, dens=6, two=True)
    # the tower
    a0, a1, t0, t1 = 10.25, 15.85, 9.2, 14.8; TH, tap, ins = 25.2, .15, .42; C4 = [(a0, t1), (a1, t1), (a1, t0), (a0, t0)]; cn = np.array(c.pt((a0 + a1) / 2, (t0 + t1) / 2)); tops = []
    for i in range(4):
        F = Taper30(W, np.array(c.pt(*C4[i])), np.array(c.pt(*C4[(i + 1) % 4])), yb - lo * S, TH + lo, 'brick', BR, tap, ins, .5, 6); F.lo = lo; L = F.W; tp = [(0, lo + TH), (L / 2, lo + TH + .95), (L, lo + TH)]; of = (.0, .55, -.35, .2)[i]
        hs = [pent30(L / 2, 1.55, lo + TH - 3.55, 2.1, .55, .6)] + [pent30(L / 2 + of * s_, .52, lo + v, 1.05, .30, .16) for v, s_ in ((17.0, 1), (13.0, -1), (9.0, 1), (5.2, -1))] + ([pent30(L / 2, 1.9, lo + .55, 1.9, .95, .7)] if i == 0 else []); strip30(c, F, tp, hs, dirt=.5)
        for k_, h in enumerate(hs):
            big = k_ == 0
            if big:                                                          # the bell chamber: louvres
                pane30(c, F, h, 1, 1, .35, (.10, .085, .07), .09, 0, (.02, .02, .022)); [F.box('trim', h[0] + .05, h[1] - .05, h[2] + .22 + j * .27, h[2] + .30 + j * .27, -.34, -.12, (.19, .145, .10), .3, 'ftu', dens=4, occ=False) for j in range(7)]
            else: pane30(c, F, h, 3 if k_ == 5 else 1, 4 if k_ == 5 else 2, .22, WT if k_ == 5 else (.12, .11, .10), .05, .3)
            for p, q in zip(h[3], h[3][1:]): W.cyl('plain', F.P(*p, .01), F.P(*q, .01), .07 * S, .07 * S, (.34, .27, .18), 4, dens=4)
        g_ = min(hgt.h1(*F.P(L * k, 0, .06)[[0, 2]]) + KH for k in (0, .5, 1)); dd = (F.P(0, 0)[1] - g_) / S; dd > -.04 and F.q('brick', 0, -dd - .35, L, .01, 0, BR, .8, dens=4)
        if i == 1: [F.box('trim', L / 2 + 1.35 - a, L / 2 + 1.35 + a, lo + 21.0 - b, lo + 21.0 + b, .02, .08, (.05, .05, .055), .1, 'flrtu', dens=5) for a, b in ((.045, .75), (.38, .045))]
        tops += [F.P(0, lo + TH, .34), F.P(L / 2, lo + TH + .95, .34)]
    for i in range(4):                                                         # a second skin inside, so that no daylight shows at the joints
        m0 = np.array(c.pt((a0 + a1) / 2, (t0 + t1) / 2)); q = [m0 + (np.array(c.pt(*C4[j % 4])) - m0) * k for j, k in ((i, .84), (i + 1, .84), (i + 1, .70), (i, .70))]; W.poly('plain', [up3(q[0], -.2), up3(q[1], -.2), up3(q[2], TH), up3(q[3], TH)], tuple(.55 * v for v in BR), dens=2, two=True)
    ap = np.array([cn[0], yb + (TH + 2.25) * S, cn[1]]); n = len(tops)
    for i in range(n): p, q = tops[i], tops[(i + 1) % n]; m = (lambda e: e)(p); W.poly('metal', up_([p, q, ap]), CU, dirt=.4, dens=6, two=True); W.poly('trim', [p - Y * .22 * S, q - Y * .22 * S, q, p], (.075, .060, .048), dens=6, two=True)
    sf = [p - Y * .2 * S for p in tops]; md = np.mean(sf, 0); [W.poly('trim', [sf[i], sf[(i + 1) % n], md], (.055, .045, .038), dens=4, two=True) for i in range(n)]
    W.cyl('metal', ap - Y * .3 * S, ap + Y * 2.5 * S, .30 * S, .035 * S, CU, 6, dens=5); z = ap + Y * 2.4 * S; W.cyl('trim', z, z + Y * 1.35 * S, .035 * S, .03 * S, (.05, .05, .05), 5, dens=4); e = np.append(c.U, 0)[[0, 2, 1]] * .42 * S; W.cyl('trim', z + Y * .9 * S - e, z + Y * .9 * S + e, .03 * S, .03 * S, (.05, .05, .05), 5, dens=4)
    return c
LANDM[696230930] = l_steph30
# ---- Dalmuir Bowling Club: a blank block of grey roughcast to the street, and a lighter wing with a run of windows up over the green
def l_dbc30(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = min(q[2] for q in c.b['seg']); GR, WT, BK, RFG = (.455, .450, .435), (.54, .535, .515), (.032, .033, .036), (.060, .060, .062); H = 6.05
    f, _, lo = c.box4(-10.6, .9, 3.8, 12.2, H, 'harl', GR, dens=(8, 5, 4, 6), y=y); g, _, _ = c.box4(.9, 10.6, 3.8, 12.2, H + .32, 'harl', GR, dens=(8, 7, 4, 4), y=y)
    for q in (f[0], f[3], g[0]): q.dirt = .95; q.zone(0, 0, q.W, lo + .38, 'plain', BK)
    F, G = f[0], g[0]; glaze(c, F, 3.1, lo + 4.0, 3.3, 1.05, 3, 'ioff', .0, UP, .1, mul=.07)
    vent = lambda q, u, v: (q.box('trim', u, u + .34, v, v + .36, .0, .03, (.030, .028, .026), .2, 'flrt', dens=6), q.box('plain', u - .03, u + .37, v - .06, v, 0, .07, (.30, .29, .27), .4, 'flrtu', dens=5)); vent(F, F.W - 1.0, lo + 4.75); vent(G, 5.3, lo + 4.55); vent(G, 1.4, lo + 3.3)
    for q, us in ((F, (4.75, 8.9)), (G, (.02, 4.9))): [q.box('plain', u, u + .05, lo + .38, lo + H, 0, .018, (.30, .295, .28), .5, 'flr', dens=4) for u in us]
    slabdoor(c, G, 4.55, lo + .15, 1.15, 2.15, (.022, .038, .075), 1, .12, 0); G.box('plain', 4.3, 5.95, lo - .4, lo + .14, 0, .9, (.33, .32, .30), .5, 'flrt', dens=5); glaze(c, G, 7.15, lo + 1.15, 1.9, 1.25, 3, 'ioff', .0, UP, .1, mul=.07)
    for u, v in ((2.55, 2.15), (3.45, 2.3)): G.box('trim', u, u + .78, lo + v, lo + v + .58, .05, .36, (.42, .42, .40), .4, 'flrtu', dens=6); disc = [G.P(u + .32 + .22 * math.cos(t), lo + v + .29 + .22 * math.sin(t), .37) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]; W.poly('trim', disc, (.035, .035, .037), dens=6)
    W.poly('trim', [G.P(.95 + .36 * math.cos(t), lo + 2.35 + .36 * math.sin(t), .05) for t in np.linspace(0, 2 * math.pi, 15)[:-1]], (.58, .58, .57), dens=6); G.box('trim', 6.35, 6.6, lo + .9, lo + 1.7, 0, .12, BK, .2, 'flrt', dens=5); cylp_ = lambda a, b, r, k=(.10, .10, .105): W.cyl('trim', a, b, r * S, r * S, k, 5, dens=4)
    pt = lambda a, t, h: np.array([c.pt(a, t)[0], y + KH + h * S, c.pt(a, t)[1]]); cylp_(pt(10.0, 11.4, H), pt(10.0, 11.4, H + 2.6), .03); [F.box('trim', .5 + i * .0, .7, lo + 3.1, lo + 3.3, 0, .15, (.55, .55, .54), .2, 'flrtu', dens=4) for i in (0,)]
    Q = f[3]; window(c, Q, Q.W * .55, lo + 3.9, .8, 1.1, 'win1', 'stair', UP, GR)
    # towards the green: white roughcast, dark eaves, windows from end to end
    w, _, _ = c.box4(-2.4, 10.6, -12.1, 3.8, H + .55, 'harl', WT, dens=(4, 7, 5, 5), y=y); R, B = w[1], g[1]
    for q, v, h in ((B, 3.35, 1.45), (R, 3.25, 1.75)): q.zone(0, 0, q.W, lo + 9, 'harl', WT); q.zone(0, 0, q.W, lo + .35, 'plain', BK); glaze(c, q, .7, lo + v, q.W - 1.4, h, max(3, int(q.W / 1.7)), 'imkt', .5, UP, .12, rail=h * .68, span=3, mul=.08); q.box('plain', .5, q.W - .5, lo + v - .9, lo + v - .75, 0, .1, (.40, .39, .37), .4, 'flrtu', dens=5)
    [window(c, w[2], x, lo + 3.3, 1.6, 1.3, 'win2', 'stair', UP, WT) for x in (2., 6., 10.)]; [window(c, w[3], x, lo + 1.1, 1.4, 1.1, 'win2', 'stair', UP, WT) for x in (4., 10.)]
    for k, h, o in ((f, H, .10), (g, H + .32, .12), (w, H + .55, .55)): fin(k); flat(c, k, lo + h - .04, .1, RFG, (.13, .13, .135), over=o)
    for q, h in ((R, H + .55), (B, H + .32)): q.box('trim', -.5 if q is R else 0, q.W + (.5 if q is R else 0), lo + h - .28, lo + h + .1, 0, .6, (.055, .050, .048), .2, 'flrtu', dens=6)
    for bx, h in (((-10.3, .9, 4.1, 11.9), H), ((.9, 10.3, 4.1, 11.9), H + .3), ((-2.1, 10.3, -11.8, 4.1), H + .5)):      # a second skin inside, so that no daylight shows at the joints
        b0, b1, s0, s1 = bx; C_ = [(b0, s1), (b1, s1), (b1, s0), (b0, s0)]; [W.poly('plain', [pt(*C_[i], 0), pt(*C_[(i + 1) % 4], 0), pt(*C_[(i + 1) % 4], h), pt(*C_[i], h)], (.16, .158, .152), dens=2, two=True) for i in range(4)]
    NIGHT and W.pts.append((G.P(5.1, lo + 2.7, .6), (1, .82, .58), .5)); return c
LANDM[1159411705] = l_dbc30
# ---- pairs of houses of the thirties, each half as its owner has it
BN30, RD30, SL30, TB30 = (.104, .078, .064), (.205, .082, .056), (.078, .082, .090), (.160, .080, .058)
def hip30(c, box, e, rise, rcs, ov=.42, hip=(1., 1.), mat='tile', y=None, fr=(.58, .58, .56), rid=None):
    """a hipped roof over a block, each half its own colour, ridge and hips capped. e: eaves above the floor"""
    a0, a1, t0, t1 = box; W = c.w; y = c._y if y is None else y; at = lambda a, t, h: (lambda p: np.array([p[0], y + KH + h * S, p[1]]))(c.pt(a, t)); D = (t1 - t0) / 2; tm = (t0 + t1) / 2; am = (a0 + a1) / 2; dn = e - ov * rise / D; r0, r1 = (a0 + D * .92 * hip[0] if hip[0] else a0 - .15), (a1 - D * .92 * hip[1] if hip[1] else a1 + .15); r0, r1 = min(r0, am - .05), max(r1, am + .05); x0, x1 = a0 - (ov if hip[0] else .15), a1 + (ov if hip[1] else .15); top = e + rise; k = dict(dirt=.5, dens=5, two=True)
    for tt in (t0 - ov, t1 + ov): [W.poly(mat, up_([at(p, tt, dn), at(am, tt, dn), at(am, tm, top), at(r, tm, top)]), rc, **k) for p, r, rc in ((x0, r0, rcs[0]), (x1, r1, rcs[1]))]
    for h, x, r, rc in ((hip[0], x0, r0, rcs[0]), (hip[1], x1, r1, rcs[1])): h and W.poly(mat, up_([at(x, t0 - ov, dn), at(x, t1 + ov, dn), at(r, tm, top)]), rc, **k)
    rg = lambda a, b, rc: W.cyl('tile', a, b, .10 * S, .10 * S, tuple(1.12 * v for v in (rid or rc)), 5, dens=3); rg(at(r0, tm, top + .03), at(am, tm, top + .03), rcs[0]); rg(at(am, tm, top + .03), at(r1, tm, top + .03), rcs[1])
    for h, x, r, rc in ((hip[0], x0, r0, rcs[0]), (hip[1], x1, r1, rcs[1])): h and [rg(at(x, tt, dn + .04), at(r, tm, top + .03), rc) for tt in (t0 - ov, t1 + ov)]
    q = [(x0, t1 + ov), (x1, t1 + ov), (x1, t0 - ov), (x0, t0 - ov)]
    for i in range(4):
        if (i == 1 and not hip[1]) or (i == 3 and not hip[0]): continue
        p, r = at(*q[i], dn), at(*q[(i + 1) % 4], dn); W.poly('trim', [p - Y * .17 * S, r - Y * .17 * S, r + Y * .01, p + Y * .01], fr, dens=5, two=True); n = np.append(c.b['d'] if i in (0, 2) else c.U, 0)[[0, 2, 1]] * (1 if i in (0, 1) else -1) * .06 * S; W.cyl('trim', p + n, r + n, .055 * S, .055 * S, (.44, .44, .43), 5, dens=3)
    W.poly('trim', [at(*p, dn - .15) for p in q], tuple(.8 * v for v in fr), dens=3, two=True)
    return at
def l_semi30(Lh, Rh, rc, box=None, d=None, H=5.35, rise=None, ext=(), hip=(1., 1.), chim=None, rmat='tile', wv=(.95, 3.55), ww=2.55, pots=4, floor=.0):
    """Lh, Rh: the halves from the left as you face them: dict(m=(stuff, colour), low=colour of the ground floor, w='bow'|'flat'|'box', dr='front'|'side'|None, dc=door, fr=window frames, po=porch)"""
    def g(c):
        d is not None and reface(c, d); a0, a1, t0, t1 = box or bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = c._y = min(q[2] for q in c.b['seg']) + floor * S; am = (a0 + a1) / 2; rs = rise or (t1 - t0) / 2 * .58; c.splits.append((a0, am)); c.splits.append((am, a1)); c.open = lambda *a, **k: True
        for i, o in enumerate((Lh, Rh)):
            x0, x1 = (a0, am) if i == 0 else (am, a1); mt, cl = o['m']; f, _, lo = c.box4(x0, x1, t0, t1, H, mt, cl, dens=(9, 6, 6, 6), y=y); F, Rr, B, Lf = f; w = F.W; Sd = Lf if i == 0 else Rr; c.wall = cl; fr = o.get('fr', UP); X = lambda u, ww_=0.: u if i == 0 else w - u - ww_      # u from the outer end
            lw = o.get('low'); [q.zone(0, 0, q.W, lo + .32, 'plain', o.get('base', tuple(.55 * v for v in cl))) for q in (F, Sd, B)]; lw and [q.zone(0, lo + .32, q.W, lo + 2.72, o.get('lowm', mt), lw) for q in (F, Sd, B)]
            dr = o.get('dr', 'front'); wd = o.get('ww', ww); u0 = w - wd - o.get('in', .45); g_ = lo + .14
            for v, h, us in ((wv[0], 1.42, 'live'), (wv[1], 1.28, 'bed')):
                wk = o.get('w', 'bow')
                if wk == 'bow': bow(c, F, X(u0, wd), lo + v, wd, h, .24, fr, tuple(min(.6, 1.05 * x) for x in (cl if v > 2 or not lw else lw)))
                elif wk == 'box': glaze(c, F, X(u0, wd), lo + v, wd, h, 4, 'inight', .5, fr, .05, rail=h * .70, span=4, lc=WRM, mul=.07)
                else: window(c, F, X(u0, wd), lo + v, wd, h, 'win3', us, fr, cl)
            if dr == 'front':
                u = X(.55, .95); door(c, F, u, g_, .95, 2.05, o.get('dc', (.60, .60, .58)), wall=cl); [F.box('plain', u - .2 - .16 * k, u + 1.15 + .16 * k, lo - .6, g_ - .02 - .16 * k, 0, .55 + .32 * k, (.36, .35, .33), .4, 'flrt', dens=5) for k in range(2)]; window(c, F, X(.58, .85), lo + wv[1] + .1, .85, 1.05, 'win1', 'bath', fr, cl); po = o.get('po')
                if po == 'flat': F.box('trim', u - .35, u + 1.3, g_ + 2.15, g_ + 2.30, 0, .75, (.52, .52, .50), .3, 'flrtu', dens=6)
                elif po: canopy(c, F, u + .48, g_ + 2.2, 1.9, .95, po, True)
                else: [F.box('plain', u - .16, u, g_ - .02, g_ + 2.18, 0, .05, (.52, .51, .48), .3, 'flrt', dens=6), F.box('plain', u + .95, u + 1.11, g_ - .02, g_ + 2.18, 0, .05, (.52, .51, .48), .3, 'flrt', dens=6), F.box('plain', u - .16, u + 1.11, g_ + 2.06, g_ + 2.22, 0, .06, (.52, .51, .48), .3, 'flrtu', dens=6)]
            elif dr == 'side':
                m = Sd.W * (.36 if i else .64); door(c, Sd, m - .5, g_, 1.0, 2.05, o.get('dc', (.05, .05, .055)), wall=cl); [Sd.box('plain', m - .75 - .0 * k, m + .75, lo - .8, g_ - .02 - .17 * k, 0, .7 + .30 * k, o.get('st', (.36, .35, .33)), .4, 'flrt', dens=5) for k in range(3)]; Sd.box('trim', m - .62, m + .62, g_ + 2.06, g_ + 2.2, 0, .07, UP, .2, 'flrtu', dens=6); window(c, Sd, m - .42, lo + 3.55, .8, 1.25, 'win1', 'stair', fr, cl)
            if dr != 'side': window(c, Sd, Sd.W * .5 - .4, lo + 3.5, .8, 1.2, 'win1', 'stair', fr, cl)
            [window(c, B, w * p - .75, lo + v, 1.5, 1.2, 'win2', us, fr, cl) for p, us in ((.28, 'kit'), (.74, 'bed')) for v in (.95, 3.5)]; pipe(c, F, X(.16), lo + .1, lo + H - .15, (.50, .50, .49)); i == 0 and pipe(c, F, w - .1, lo + .1, lo + H - .15, (.50, .50, .49)); pipe(c, Sd, .2 if i else Sd.W - .2, lo + .1, lo + H - .15, (.50, .50, .49)); fin(f)
        at = hip30(c, (a0, a1, t0, t1), H, rs, rc, hip=hip, mat=rmat); Fq = Frame(W, c.pt(a0, t1), c.pt(a1, t1), y + KH, 1., 'plain', (.3, .3, .3)); cm, cc = chim or ('harl', tuple(.62 * v for v in Lh['m'][1])); chimney(c, Fq, am - a0, -(t1 - t0) / 2, H + rs - .75, 1.95, 1.7, .78, cm, cc, pots, along=False)
        for bx, h, mt, cl, rk, rcx, wn in ext:      # what has been built on: a box, its height, its walls, and a roof leaning from a side or flat
            f, _, l2 = c.box4(*bx, h, mt, cl, dens=(6, 6, 5, 6), y=y); [q.zone(0, 0, q.W, l2 + .3, 'plain', tuple(.55 * v for v in cl)) for q in f]
            for j, us, k in wn: q = f[j]; (door(c, q, q.W * us - .46, l2 + .14, .92, 2.02, k if isinstance(k, tuple) else None, wall=cl) if k != 'win' else window(c, q, q.W * us - .6, l2 + 1.0, 1.2, 1.15, 'win2', 'kit', UP, cl))
            fin(f); b0, b1, s0, s1 = bx; W.solids.append([list(map(float, c.pt(a, t))) for a, t in ((b0, s0), (b1, s0), (b1, s1), (b0, s1))])
            if rk == 'flat': flat(c, f, l2 + h - .05, .12, (.50, .50, .48))
            else:
                hi = h + 1.25; q = {'r': [(b0, s0 - .2, hi), (b0, s1 + .25, hi), (b1 + .3, s1 + .25, h - .12), (b1 + .3, s0 - .2, h - .12)], 'l': [(b1, s0 - .2, hi), (b1, s1 + .25, hi), (b0 - .3, s1 + .25, h - .12), (b0 - .3, s0 - .2, h - .12)], 'b': [(b0 - .2, s1, hi), (b1 + .2, s1, hi), (b1 + .2, s0 - .3, h - .12), (b0 - .2, s0 - .3, h - .12)], 'f': [(b0 - .2, s0, hi), (b1 + .2, s0, hi), (b1 + .2, s1 + .3, h - .12), (b0 - .2, s1 + .3, h - .12)]}[rk]; W.poly('tile', up_([at(*p) for p in q]), rcx, dirt=.5, dens=6, two=True); lo2 = [at(*p) for p in q[2:]]; W.poly('trim', [lo2[0] - Y * .16 * S, lo2[1] - Y * .16 * S, lo2[1], lo2[0]], (.56, .56, .54), dens=5, two=True)
                for p0, p1 in {'r': [((b0, s), (b1, s)) for s in (s0, s1)], 'l': [((b1, s), (b0, s)) for s in (s0, s1)], 'b': [((a, s1), (a, s0)) for a in (b0, b1)], 'f': [((a, s0), (a, s1)) for a in (b0, b1)]}[rk]: W.poly(mt, [at(*p0, h - .05), at(*p1, h - .05), at(*p0, hi - .03)], cl, dirt=.4, dens=6, two=True)
        return c
    return g
DS30 = 'dash'; BR30, TN30, GB30 = c3('9b8569'), c3('ab9679'), c3('8f8273'); CM30, WH30, GW30 = c3('ddd5bd'), c3('e6e5df'), c3('c9c9c5'); WD30, BK30, RB30 = (.60, .60, .58), (.035, .036, .040), (.125, .028, .024); DF30 = (.060, .050, .048)
LANDM[1368103069] = l_semi30(dict(m=('harl', CM30), dr='side', dc=WD30), dict(m=('harl', WH30), dr=None, w='bow'), (RD30, BN30), d=(-.47, .88), box=(-7.0, 7.0, -4.7, 4.7), ext=(((7.0, 9.6, -4.2, 1.6), 2.45, 'harl', WH30, 'r', BN30, ((1, .5, 'win'), (0, .5, WD30))),))
LANDM[1368103070] = l_semi30(dict(m=('harl', WH30), dr='side', dc=WD30), dict(m=(DS30, BR30), dr='front', dc=WD30), ((.112, .100, .092),) * 2, box=(-6.5, 4.5, -2.6, 7.0), ext=(((4.5, 6.5, -2.0, 4.6), 2.5, DS30, BR30, 'flat', BN30, ((0, .5, 'win'),)), ((-6.5, 3.5, -7.1, -2.6), 2.5, 'harl', WH30, 'b', BN30, ((2, .3, 'win'), (2, .7, 'win')))))
LANDM[1368103071] = l_semi30(dict(m=(DS30, BR30), dr='side', dc=BK30), dict(m=('harl', GW30), dr='side', dc=WD30), ((.106, .090, .068),) * 2, box=(-6.0, 6.0, -2.5, 6.6), ext=(((-5.5, 4.0, -7.4, -2.5), 2.5, DS30, BR30, 'b', BN30, ((2, .3, 'win'), (2, .7, 'win'))),))
LANDM[1368103072] = l_semi30(dict(m=(DS30, TN30), dr='front', dc=WD30), dict(m=(DS30, BR30), dr='side', dc=BK30), ((.132, .088, .070), (.120, .082, .066)), box=(-6.3, 6.3, -2.9, 6.3), ext=(((-4.5, 5.5, -6.7, -2.9), 2.5, DS30, BR30, 'flat', BN30, ((2, .3, 'win'), (2, .7, 'win'))),))
LANDM[1368103073] = l_semi30(dict(m=(DS30, GB30), low=WH30, lowm='harl', dr='side', dc=WD30, w='bow'), dict(m=(DS30, BR30), dr='front', dc=(.10, .035, .028), po=TB30), ((.168, .086, .064), (.160, .080, .060)), box=(-6.6, 4.7, -2.8, 6.3), ext=(((-.3, 6.4, -6.2, -2.8), 2.5, DS30, BR30, 'b', BN30, ((2, .5, 'win'),)),))
LANDM[1159411704] = l_semi30(dict(m=(DS30, BR30), dr='side', dc=WD30), dict(m=('harl', WH30), dr='side', dc=BK30, fr=DF30), ((.185, .078, .054), (.118, .080, .062)), box=(-6.7, 4.6, -1.7, 7.0), ext=(((.8, 6.5, -7.0, -1.7), 2.5, 'harl', WH30, 'b', (.125, .070, .052), ((1, .4, 'win'), (2, .5, 'win'))),))
LANDM[1159411702] = l_semi30(dict(m=(DS30, BR30), dr='front', dc=WD30), dict(m=(DS30, BR30), dr='side', dc=BK30, st=(.330, .085, .050)), ((.126, .078, .062),) * 2, d=(.9, .43), box=(-5.6, 5.4, -2.7, 6.2), ext=(((-.1, 5.6, -6.2, -2.7), 2.55, DS30, BR30, 'b', (.120, .078, .064), ((1, .5, 'win'), (2, .5, 'win'))),), floor=.25)
LANDM[1159411701] = l_semi30(dict(m=('harl', CM30), dr='side', dc=WD30), dict(m=(DS30, GB30), dr='side', dc=RB30, fr=DF30), ((.098, .086, .078),) * 2, box=(-5.8, 5.8, -3.3, 5.7), ext=(((.4, 5.8, -5.7, -3.3), 2.5, DS30, BR30, 'flat', BN30, ()),))
LANDM[1159411700] = l_semi30(dict(m=(DS30, BR30), dr='side', dc=WD30), dict(m=(DS30, TN30), dr='side', dc=BK30), (BN30, TB30), box=(-5.7, 5.7, -1.1, 7.4), ext=(((1.4, 5.7, -7.5, -1.1), 2.5, DS30, BR30, 'b', BN30, ((1, .5, 'win'),)),))
for _i, _l, _r, _k in ((1368103068, dict(m=(DS30, GB30), dr='front', dc=(.055, .12, .17), po=SL30), dict(m=('harl', GW30), dr='side', dc=WD30, fr=DF30), (BN30, (.118, .088, .072))), (1368103067, dict(m=('harl', CM30), dr='side', dc=WD30), dict(m=(DS30, TN30), dr='side', dc=BK30), (RD30, RD30)), (1368103066, dict(m=(DS30, BR30), dr='side', dc=WD30), dict(m=(DS30, BR30), dr='side', dc=RB30), (TB30, TB30)), (1368103065, dict(m=('harl', WH30), dr='side', dc=BK30), dict(m=(DS30, GB30), dr='side', dc=WD30), (RD30, TB30))): LANDM[_i] = l_semi30(_l, _r, _k)
# Second Avenue, across from the church: white over red brick
RK30, RP30 = c3('a04a38'), (.300, .075, .050)
LANDM[1357620020] = l_semi30(dict(m=('harl', c3('cdb98f')), low=(.215, .095, .062), lowm='brick', dr='side', dc=WD30, w='box'), dict(m=('harl', WH30), low=(.285, .075, .052), lowm='brick', dr='side', dc=WD30, w='box'), ((.098, .080, .070),) * 2, d=(-.69, .73), box=(-7., 7., -4.6, 4.6), chim=('brick', (.250, .085, .055)))
LANDM[1357620019] = l_semi30(dict(m=('harl', CM30), low=RP30, lowm='brick', dr='front', dc=WD30, w='box', po='flat', **{'in': .5}), dict(m=('harl', WH30), low=(.285, .075, .052), lowm='brick', dr='front', dc=WD30, w='box', **{'in': .5}), ((.090, .076, .068),) * 2, d=(-.72, .70), box=(-7.6, 7.6, -3.7, 3.7), rise=2.5, chim=('brick', (.265, .090, .058)))
# ---- the cream house with twin gables on the Ramsay Street corner, and the pair at 26 and 28 Park Road in the same manner but older and steeper
def gab30(c, a0, a1, t0, t1, H, rise, mat, col, rc, edge, rmat='slate', y=None, face=None, back=None):
    """a wing whose gable looks out along the front"""
    f, _, lo = c.box4(a0, a1, t0, t1, H, mat, col, dens=(9, 6, 5, 6), y=y); F = f[0]; L = F.W; face and face(F, lo, L); fin(f); gable(c, F, rise, mat, col); W = c.w; at = lambda a, t, h: (lambda p: np.array([p[0], y + KH + h * S, p[1]]))(c.pt(a, t)); m = (a0 + a1) / 2; ov = .38; e = H - ov * rise / (L / 2); tb = t0 if back is None else back
    for x in (a0 - ov, a1 + ov): W.poly(rmat, up_([at(x, tb, e), at(x, t1 + .35, e), at(m, t1 + .35, H + rise), at(m, tb, H + rise)]), rc, dirt=.5, dens=6, two=True); z = [at(x, t1 + .36, e - .04), at(m, t1 + .36, H + rise - .04)]; W.poly('trim', [z[0] - Y * .24 * S, z[1] - Y * .26 * S, z[1] + Y * .06 * S, z[0] + Y * .06 * S], edge, dens=6, two=True)
    W.cyl('tile', at(m, tb, H + rise + .03), at(m, t1 + .35, H + rise + .03), .10 * S, .10 * S, tuple(1.3 * v for v in rc), 5, dens=3); return f, lo
def l_twin30(c):
    reface(c, (-.72, .69)); c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = c._y = min(q[2] for q in c.b['seg']); CR, GT = c3('d9d2bc'), (.60, .60, .58); a0, a1, t0, t1 = bbox(c); am = (a0 + a1) / 2; H = 4.9; BRW = (.10, .045, .030)
    for i, (x0, x1, tt) in enumerate(((a0, am, t1), (am, a1, t1 - .9))):
        fr = UP if i == 0 else BRW
        def face(F, lo, L): F.zone(0, 0, L, lo + .35, 'plain', (.24, .22, .19)); window(c, F, L / 2 - 1.15, lo + 3.45, 2.3, 1.25, 'win3', 'bed', fr, CR); bow(c, F, L / 2 - 1.35, lo + .9, 2.7, 1.4, .5, fr, CR)
        gab30(c, x0, x1, t0, tt, H, 2.35, 'harl', CR, SL30, GT, 'slate', y, face)
    at = lambda a, t, h: (lambda p: np.array([p[0], y + KH + h * S, p[1]]))(c.pt(a, t)); Fq = Frame(W, c.pt(a0, t1), c.pt(a1, t1), y + KH, 1., 'plain', (.3, .3, .3)); chimney(c, Fq, a1 - a0 - .5, -(t1 - t0) * .55, H - 1., 3.4, 1.3, .75, 'brick', (.240, .095, .062), 3, along=False); f, _, lo = c.box4(a1 - .1, a1 + .9, t0 + 1., t0 + 4., 2.4, 'harl', CR, y=y); door(c, f[0], .05, lo + .1, .9, 2.0, (.08, .035, .025)); fin(f); flat(c, f, lo + 2.35, .1, (.4, .4, .38)); return c
LANDM[1357620021] = l_twin30
def l_park30(c):
    """26 and 28 Park Road: steep slated gables edged in dark green, a bay below and a wide window above in each, slate hoods, porches on posts at the ends"""
    reface(c, (-.99, .15)); c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = c._y = min(q[2] for q in c.b['seg']); SL, GN = (.085, .088, .096), (.018, .070, .058); H = 4.95; at = lambda a, t, h: (lambda p: np.array([p[0], y + KH + h * S, p[1]]))(c.pt(a, t)); A, T0, T1 = 8.0, -5.2, 2.6; RS = 3.55
    for s_, cl in ((-1, c3('e2e2dc')), (1, c3('dcd3b6'))):
        x0, x1 = (-A, 0) if s_ < 0 else (0, A); f, _, lo = c.box4(x0, x1, T0, T1, H, 'harl', cl, dens=(7, 6, 6, 6), y=y); E_ = f[3] if s_ < 0 else f[1]; B = f[2]; [q.zone(0, 0, q.W, lo + .3, 'plain', (.17, .165, .155)) for q in f]; c.wall = cl
        [window(c, E_, E_.W * p - .5, lo + v, 1.0, 1.25, 'win1', 'stair', UP, cl) for p in (.3, .7) for v in (1.0, 3.5)]; [window(c, B, B.W * p - .7, lo + v, 1.4, 1.2, 'win2', 'kit', UP, cl) for p in (.25, .7) for v in (.95, 3.45)]; gable(c, E_, RS, 'harl', cl); F = f[0]; u = F.W - 1.25 if s_ > 0 else 1.25; door(c, F, u - .48, lo + .14, .95, 2.1, BK30, wall=cl); fin(f)
        def face(G, l2, L): G.zone(0, 0, L, l2 + .3, 'plain', (.17, .165, .155)); window(c, G, L / 2 - 1.1, l2 + 3.5, 2.2, 1.35, 'win4' if 'win4' in MATS_ else 'win3', 'bed', UP, cl); W.poly('slate', [G.P(L / 2 - 1.75, l2 + 2.66, .85), G.P(L / 2 + 1.75, l2 + 2.66, .85), G.P(L / 2 + 1.35, l2 + 3.15, 0), G.P(L / 2 - 1.35, l2 + 3.15, 0)], SL, dirt=.4, dens=6, two=True); bow(c, G, L / 2 - 1.5, l2 + .82, 3.0, 1.62, .62, UP, cl)
        g0, g1 = (-5.15, -.02) if s_ < 0 else (.02, 5.15); gab30(c, g0, g1, T0 + 2., 5.2, H, RS - .1, 'harl', cl, SL, GN, 'slate', y, face, back=(T0 + T1) / 2)
        for p in ((g1 + 2.55 if s_ > 0 else g0 - 2.55, 5.0), (g1 + .25 if s_ > 0 else g0 - .25, 5.0)): q = at(*p, 0); W.cyl('trim', q + Y * .5 * S, q + Y * 2.45 * S, .07 * S, .07 * S, GN, 6, dens=5); F2 = None; W.solids.append([[float(q[0] - .06), float(q[2])], [float(q[0] + .06), float(q[2])]])
        px = sorted((g1 if s_ > 0 else g0, s_ * 8.1)); W.poly('slate', up_([at(px[0] - .1, T1 - .1, 3.75), at(px[1] + .1, T1 - .1, 3.75), at(px[1] + .1, 5.45, 2.45), at(px[0] - .1, 5.45, 2.45)]), SL, dirt=.4, dens=6, two=True); W.poly('trim', [at(px[0] - .1, 5.46, 2.28), at(px[1] + .1, 5.46, 2.28), at(px[1] + .1, 5.46, 2.46), at(px[0] - .1, 5.46, 2.46)], GN, dens=6, two=True)
        k, _, l3 = c.box4(min(s_ * 8.0, s_ * 7.72), max(s_ * 8.0, s_ * 7.72), T1, 5.1, .95, 'harl', cl, y=y); fin(k); flat(c, k, l3 + .92, .04, (.34, .33, .31))
    tm = (T0 + T1) / 2; D = (T1 - T0) / 2; e = H - .4 * RS / D
    for tt in (T0 - .4, T1 + .4): W.poly('slate', up_([at(-A - .25, tt, e), at(A + .25, tt, e), at(A + .25, tm, H + RS), at(-A - .25, tm, H + RS)]), SL, dirt=.5, dens=5, two=True)
    for x in (-A - .26, A + .26):
        for tt in (T0 - .4, T1 + .4): a, b = at(x, tt, e), at(x, tm, H + RS); W.poly('trim', [a - Y * .22 * S, b - Y * .24 * S, b + Y * .04 * S, a + Y * .04 * S], GN, dens=6, two=True)
    W.cyl('tile', at(-A - .2, tm, H + RS + .03), at(A + .2, tm, H + RS + .03), .11 * S, .11 * S, (.16, .10, .085), 5, dens=3); Fq = Frame(W, c.pt(-A, T1), c.pt(A, T1), y + KH, 1., 'plain', (.3, .3, .3)); chimney(c, Fq, A, -D + .2, H + RS - .9, 2.5, 2.1, .85, 'harl', (.52, .51, .48), 5, along=False); return c
LANDM[1368103091] = l_park30
def l_long30(c):
    """the long pair beside it: one half white with black toothed corners, the other brown-grey dash"""
    reface(c, (-.98, .2)); c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = c._y = min(q[2] for q in c.b['seg']); a0, a1, t0, t1 = -9., 9., -4.4, 4.4; H = 5.15; SL = (.088, .086, .088); BK = (.030, .030, .032)
    for i, (x0, x1, mt, cl) in enumerate(((a0, 0, DS30, c3('a79b8b')), (0, a1, 'harl', c3('e4e5e3')))):
        f, _, lo = c.box4(x0, x1, t0, t1, H, mt, cl, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; Sd = Rr if i else Lf; c.wall = cl; X = lambda u, w=0.: F.W - u - w if i else u; [q.zone(0, 0, q.W, lo + .3, 'plain', BK if i else (.2, .18, .155)) for q in f]; i == 0 and F.zone(0, lo + .3, F.W, lo + 2.65, 'brick', (.235, .100, .066))
        [window(c, F, X(u, w), lo + v, w, h, k, us, UP, cl) for u, w, v, h, k, us in ((1.1, 1.9, 3.5, 1.15, 'win3', 'bed'), (5.6, 1.9, 3.5, 1.15, 'win3', 'bed'), (1.1, 1.9, .95, 1.35, 'win3', 'live'), (6.2, 1.9, .95, 1.35, 'win3', 'live'))]; u = X(4.0, .95); door(c, F, u, lo + .12, .95, 2.05, (.56, .55, .52), wall=cl); F.box('trim', u - .5, u + 1.45, lo + 2.35, lo + 2.5, 0, .9, UP, .3, 'flrtu', dens=6)
        if i: [(q.box('trim', a, b, lo + .3 + k * .34, lo + .3 + k * .34 + .34, 0, .025, BK, .1, 'flrt', dens=5)) for k in range(14) for q, a, b in ((F, F.W - (.42 if k % 2 else .24), F.W), (Sd, 0, .24 if k % 2 else .42))]
        [window(c, B, B.W * p - .7, lo + v, 1.4, 1.2, 'win2', 'kit', UP, cl) for p in (.25, .7) for v in (.95, 3.45)]; window(c, Sd, Sd.W * .5 - .4, lo + 3.5, .8, 1.1, 'win1', 'stair', UP, cl); fin(f); gable(c, Sd, 2.85, mt, cl)
    F = Frame(W, c.pt(a0, t1), c.pt(a1, t1), y + KH - 1.1 * S, H + 1.1, 'harl', (.5, .5, .5)); roof(c, F, t1 - t0, 1.1 + H, 2.85, .4, .2, 'slate', SL, vcol=(.55, .55, .53), fasc=True); gutter(c, F, 0, F.W, 1.1 + H - .1, .4, (.4, .4, .4)); chimney(c, F, F.W * .5, -4.4, H + 1.1 + 2.1, 1.7, 1.6, .8, 'harl', (.30, .27, .235), 4, along=False); return c
LANDM[1368103092] = l_long30
# ---- the white roughcast house on the corner: slate, two tall chimneys, a gable to the front and a dormer
def l_corn30(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = c._y = min(q[2] for q in c.b['seg']); WH, SL, ED = c3('e8e8e4'), (.076, .080, .088), (.045, .045, .047); H = 4.6; at = lambda a, t, h: (lambda p: np.array([p[0], y + KH + h * S, p[1]]))(c.pt(a, t)); A0, A1, T0, T1 = -6.7, 6.7, -5.5, 3.3; RS = 3.5
    f, _, lo = c.box4(A0, A1, T0, T1, H, 'harl', WH, dens=(8, 6, 5, 6), y=y); F, Rr, B, Lf = f; [q.zone(0, 0, q.W, lo + .28, 'plain', (.16, .155, .15)) for q in f]; window(c, F, .9, lo + .9, 2.2, 1.4, 'win3', 'live', UP, WH); window(c, F, 4.6, lo + 3.2, 1.1, 1.2, 'win1', 'bed', UP, WH); door(c, F, 5.1, lo + .12, .95, 2.05, (.05, .07, .05), wall=WH); [window(c, q, q.W * p - .55, lo + v, 1.1, 1.3, 'win2', us, UP, WH) for q in (Lf, Rr) for p in (.28, .72) for v, us in ((.95, 'live'), (3.15, 'bed'))]; [window(c, B, B.W * p - .7, lo + v, 1.4, 1.2, 'win2', 'kit', UP, WH) for p in (.2, .5, .8) for v in (.95, 3.2)]; fin(f); [gable(c, q, RS, 'harl', WH) for q in (Lf, Rr)]; roof(c, F, T1 - T0, lo + H, RS, .35, .2, 'slate', SL, vcol=ED, fasc=True)
    def face(G, l2, L): G.zone(0, 0, L, l2 + .28, 'plain', (.16, .155, .15)); window(c, G, L / 2 - .95, l2 + 3.15, 1.9, 1.25, 'win3', 'bed', UP, WH); bow(c, G, L / 2 - 1.5, l2 + .85, 3.0, 1.5, .6, UP, WH)
    gab30(c, .6, 6.7, T0 + 2, 7.5, H, 2.75, 'harl', WH, SL, ED, 'slate', y, face, back=(T0 + T1) / 2); gab30(c, A0, A0 + 3.9, T0 + 2, T1 + .7, H, 1.9, 'harl', WH, SL, ED, 'slate', y, lambda G, l2, L: (window(c, G, L / 2 - .75, l2 + 3.1, 1.5, 1.2, 'win2', 'bed', UP, WH), window(c, G, L / 2 - 1.1, l2 + .9, 2.2, 1.4, 'win3', 'live', UP, WH)), back=(T0 + T1) / 2)
    Fq = Frame(W, c.pt(A0, T1), c.pt(A1, T1), y + KH, 1., 'plain', (.3, .3, .3)); [chimney(c, Fq, u, -(T1 - T0) / 2 + dd, H + RS - 1.0, 2.9, 1.5, .85, 'harl', tuple(.92 * v for v in WH), 4, along=False) for u, dd in ((4.3, .1), (12.6, .1))]; return c
LANDM[1368103089] = l_corn30
# ---- 22 and 24 Park Road: two white cottages under one slate roof, a hipped wing forward at each end, red painted brick at the foot
def l_cott30(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = c._y = min(q[2] for q in c.b['seg']); WH, GC, RB, SL = c3('e4e4e0'), c3('b9b1a0'), (.300, .070, .050), (.092, .092, .098); H = 3.0
    f, _, lo = c.box4(-9.3, 9.3, -6.4, 4.6, H, 'harl', WH, dens=(8, 6, 5, 6), y=y); F = f[0]; L = F.W; F.zone(0, 0, L * .5, F.H, DS30, GC); f[3].zone(0, 0, f[3].W, F.H, DS30, GC); [q.zone(0, 0, q.W, lo + .62, 'brick', RB) for q in f]; [door(c, F, u - .48, lo + .12, .95, 2.05, k, wall=WH) for u, k in ((L / 2 - .9, (.12, .03, .03)), (L / 2 + .9, (.05, .06, .08)))]; [window(c, F, u - .8, lo + .95, 1.6, 1.3, 'win3', 'live', UP, WH) for u in (L / 2 - 2.5, L / 2 + 2.5)]; [window(c, q, q.W * p - .6, lo + .95, 1.2, 1.2, 'win2', 'kit', UP, WH) for q in f[1:] for p in (.25, .7)]; fin(f); hip30(c, (-9.3, 9.3, -6.4, 4.6), H, 2.5, (SL, SL), mat='slate', rid=(.13, .06, .05), fr=(.5, .5, .48))
    for x0, x1, cl, m in ((-9.3, -3.3, GC, DS30), (3.4, 9.3, WH, 'harl')): g, _, l2 = c.box4(x0, x1, 3.0, 7.5, H, m, cl, dens=(8, 6, 4, 6), y=y); [q.zone(0, 0, q.W, l2 + .62, 'brick', RB) for q in g]; G = g[0]; glaze(c, G, G.W / 2 - 1.3, l2 + .95, 2.6, 1.4, 3, 'inight', .5, UP, .08, rail=.98, span=3, lc=WRM, mul=.08); fin(g); at = lambda a, t, h: (lambda p: np.array([p[0], y + KH + h * S, p[1]]))(c.pt(a, t)); m_ = (x0 + x1) / 2; e = H - .3; tt = 7.95; rk = 1.75; [W.poly('slate', up_(q), SL, dirt=.5, dens=6, two=True) for q in ([at(x0 - .4, tt, e), at(x1 + .4, tt, e), at(m_, tt - 2.9, H + rk)], [at(x0 - .4, tt, e), at(m_, tt - 2.9, H + rk), at(m_, .5, H + rk), at(x0 - .4, .5, e)], [at(x1 + .4, tt, e), at(m_, tt - 2.9, H + rk), at(m_, .5, H + rk), at(x1 + .4, .5, e)])]; [W.poly('trim', [at(*a, e - .18), at(*b, e - .18), at(*b, e + .01), at(*a, e + .01)], (.5, .5, .48), dens=5, two=True) for a, b in (((x0 - .4, tt), (x1 + .4, tt)), ((x0 - .4, tt), (x0 - .4, 4.8)), ((x1 + .4, tt), (x1 + .4, 4.8)))]; [W.cyl('tile', at(x, tt, e + .04), at(m_, tt - 2.9, H + rk + .03), .09 * S, .09 * S, (.13, .06, .05), 5, dens=3) for x in (x0 - .4, x1 + .4)]; W.cyl('tile', at(m_, tt - 2.9, H + rk + .03), at(m_, 1.5, H + rk + .03), .09 * S, .09 * S, (.13, .06, .05), 5, dens=3)
    Fq = Frame(W, c.pt(-9.3, 4.6), c.pt(9.3, 4.6), y + KH, 1., 'plain', (.3, .3, .3)); chimney(c, Fq, 9.3, -5.5, H + 1.9, 1.7, 1.9, .8, 'brick', (.230, .085, .060), 4, along=False); return c
LANDM[1368103090] = l_cott30
# ---- the stone cottages further up Stevenson Street: dormers in the slates, canted bays on either side of the door
def l_stone30(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = c._y = min(q[2] for q in c.b['seg']); BF, DR, SL = (.300, .235, .155), (.400, .330, .235), (.072, .076, .084); H = 3.55; RS = 4.0
    for i, (x0, x1) in enumerate(((-12.9, 0), (0, 12.9))):
        t1 = 7.0 + .5 * i; t0 = -2.5; f, _, lo = c.box4(x0, x1, t0, t1, H, 'rubble2', BF, dens=(9, 6, 6, 6), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = BF; [q.zone(0, 0, q.W, lo + .4, 'ashlar', tuple(.8 * v for v in DR)) for q in f]; F.box('ashlar', 0, L, lo + H - .28, lo + H, 0, .12, DR, .5, 'flrtu', dens=6); door(c, F, L / 2 - .5, lo + .2, 1.0, 2.1, r_ if (r_ := (.05, .10, .07) if i else (.14, .03, .03)) else None, wall=DR); [F.box('ashlar', a, b, lo, lo + 2.75, 0, .07, DR, .4, 'flrt', dens=6) for a, b in ((L / 2 - .78, L / 2 - .5), (L / 2 + .5, L / 2 + .78))]; F.box('ashlar', L / 2 - .78, L / 2 + .78, lo + 2.35, lo + 2.75, 0, .1, DR, .4, 'flrtu', dens=6)
        [gbay(c, F, u - 1.45, 2.9, .95, DR, tuple(.8 * v for v in DR), SL, h=2.95) for u in (L * .22, L * .78)]; [window(c, B, B.W * p - .6, lo + .95, 1.2, 1.35, 'win2', 'kit', UP, DR) for p in (.2, .5, .8)]; fin(f); [gable(c, q, RS, 'rubble2', BF) for q in ((Lf,) if i == 0 else (Rr,))] if 0 else [gable(c, q, RS, 'rubble2', BF) for q in (Lf, Rr)]; roof(c, F, t1 - t0, lo + H, RS, .3, .15, 'slate', SL, vcol=(.5, .5, .48), fasc=True); gutter(c, F, 0, L, lo + H - .05, .3)
        for p, ww in ((.22, 1.9), (.5, 1.3), (.78, 1.9)) if i == 0 else ((.28, 1.7), (.72, 1.7)):
            u = L * p; z0 = .95; G = Frame(W, F.P(u - ww / 2 - .12, 0, -z0)[[0, 2]], F.P(u + ww / 2 + .12, 0, -z0)[[0, 2]], F.P(0, 0, 0)[1], lo + H + 2.25, 'trim', (.60, .60, .58), .2, 7); G.lo = 0; gw = G.W; glaze(c, G, .12, lo + H + .85, gw - .24, 1.25, 2 if ww < 1.5 else 3, 'inight', .5, UP, .06, lc=WRM, mul=.08); G.finish(); sl = RS / ((t1 - t0) / 2); bk = z0 + 1.6
            for a_, sg in ((0, 1), (gw, -1)): W.poly('slate', [G.P(a_, lo + H + z0 * sl - .1, 0), G.P(a_, lo + H + 2.25, 0), G.P(a_, lo + H + 2.25, -(2.25 / sl - z0))], SL, dirt=.4, dens=6, two=True)
            if i == 0: W.poly('felt', up_([G.P(-.12, lo + H + 2.27, .15), G.P(gw + .12, lo + H + 2.27, .15), G.P(gw + .12, lo + H + 2.40, -2.2), G.P(-.12, lo + H + 2.40, -2.2)]), (.12, .12, .125), dens=5, two=True); G.box('trim', -.12, gw + .12, lo + H + 2.12, lo + H + 2.28, 0, .16, UP, .3, 'flrtu', dens=6)
            else: gable(c, G, .75, 'trim', (.60, .60, .58)); [W.poly('slate', up_([G.P(a_, lo + H + 2.18, .2), G.P(gw / 2, lo + H + 3.08, .2), G.P(gw / 2, lo + H + 3.08, -2.9), G.P(a_, lo + H + 2.18, -2.0)]), SL, dirt=.4, dens=6, two=True) for a_ in (-.15, gw + .15)]; [W.poly('trim', [G.P(a_, lo + H + 2.02, .21), G.P(gw / 2, lo + H + 2.90, .21), G.P(gw / 2, lo + H + 3.08, .21), G.P(a_, lo + H + 2.18, .21)], UP, dens=6, two=True) for a_ in (-.15, gw + .15)]
        [chimney(c, F, u, -(t1 - t0) / 2, lo + H + RS - .8, 1.9, 1.5, .75, 'ashlar', tuple(.8 * v for v in DR), 4, along=False) for u in ((.45,) if i == 0 else (.2, L - .45))]
    [(lambda k: ([window(c, q, q.W / 2 - .6, 1.1 + .95, 1.2, 1.2, 'win2', 'kit', UP, WH30) for q in k[1:4]], fin(k), flat(c, k, 1.1 + 2.7, .12, (.3, .3, .29))))(c.box4(*R, 2.8, 'harl', WH30, y=y)[0]) for R in ((-9., -4., -7.7, -2.5), (5.1, 9.5, -7.0, -2.5))]; return c
LANDM[1368103074] = l_stone30
