
# ================================================= things that stood in the way, 2 January (exec'd after cbpaul28.py): archways you can go through, the BP on Great Western Road, and houses back off the kerb
def pend29(c, *strips):
    """ways through a building at ground level, each (a0, a1, t0, t1) in the building's own axes: everything else is solid"""
    g = c.b['poly'].buffer(0).simplify(.05)
    for a0, a1, t0, t1 in strips: g = g.difference(Polygon([tuple(c.pt(a, t)) for a, t in ((a0, t0), (a1, t0), (a1, t1), (a0, t1))]).buffer(0))
    for q in getattr(g, 'geoms', [g]): q.area > .2 and c.w.solids.append([[float(x), float(z)] for x, z in list(q.exterior.coords)[:-1]])
    c.nosolid = 1
def passage29(c, pts, y0, h, col, ceil=(.34, .33, .31), mat='brick'):
    """side walls and ceiling between two openings. pts: four world corners, two for each end, in order round the floor"""
    a, b, d, e = [np.array(p, float) for p in pts]; at = lambda p, v: (float(p[0]), y0 + v * S, float(p[1])); W = c.w
    for p, q in ((a, e), (b, d)): W.poly(mat, [at(p, -1.0), at(q, -1.0), at(q, h), at(p, h)], tuple(.62 * x for x in col), dirt=.6, dens=5, two=True)
    W.poly('plain', [at(a, h), at(b, h), at(d, h), at(e, h)], ceil, dens=5, two=True)
# ---- Goldenhill Court and Kilpatrick Court: the pends were drawn but could not be used
_gold29, _kilct29 = l_goldc, l_kilct
def l_goldc29(c): _gold29(c); c.b['id'] == 1164910163 and pend29(c, (-6.3, -2.1, -9., 6.)); return c
LANDM[1164910163] = l_goldc29
def l_kilct29(c):
    a0, a1, t0, t1 = bbox(c); _kilct29(c); q0 = (np.array([-1865.9, -119.1]) - c.b['cen']) @ c.U / S; pend29(c, (q0 + 1.0, q0 + 5.2, t1 - 10., t1 + 1.)); return c
LANDM[1157306768] = l_kilct29
# ---- Old Mill Court: three storeys of sandy brick round a car park, stair towers with a little gable each, and the pend off Old Mill Road
def l_oml29(c):
    c.b = dict(c.b, rc=None); W = c.w; r = c.r; BF, RB, WN = (.335, .205, .110), (.170, .062, .040), (.120, .026, .022); y = min(q[2] for q in c.b['seg']); PA, PB_, PH = -11.9, -6.9, 3.35; fh = 2.68; H = 3 * fh + .1; loc = lambda p: ((np.array([p[0], p[2]]) - c.b['cen']) @ c.U / S, (np.array([p[0], p[2]]) - c.b['cen']) @ c.b['d'] / S)
    R = [(-29.7, 0., -21.3, -12.9), (0., 17.2, -17.2, -8.9), (14.9, 22.7, -8.9, 8.6), (20.8, 28.4, 8.6, 22.5)]; g = lambda q: [tuple(c.pt(a, t)) for a, t in ((q[0], q[2]), (q[1], q[2]), (q[1], q[3]), (q[0], q[3]))]
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 1.2: return
        A, B = loc(F.P(0, 0, 0)), loc(F.P(L, 0, 0)); long_ = abs(B[0] - A[0]) > 20 and A[1] < -12; pu = sorted((v - A[0]) / (B[0] - A[0]) * L for v in (PA, PB_)) if long_ else None
        F.zone(0, 0, L, lo + .55, 'brick', RB); [F.zone(0, lo + j * fh - .12, L, lo + j * fh + .02, 'brick', RB) for j in (1, 2)]
        if pu:
            F.holes.append((pu[0], 0, pu[1], lo + PH)); F.zone(pu[0] - .5, lo + PH, pu[1] + .5, lo + PH + .42, 'plain', (.33, .30, .26)); [F.zone(u0, lo + v, u0 + .5, lo + v + .3, 'brick', RB) for u0 in (pu[0] - .5, pu[1]) for v in np.arange(.2, PH, .62)]
        k = max(1, round(L / 3.3)); sp = L / k
        for i in range(k):
            x = (i + .5) * sp; w = 1.55 if (i % 3) != 1 else .95
            for j in range(3):
                if pu and j == 0 and pu[0] - 1.4 < x < pu[1] + 1.4: continue
                window(c, F, x - w / 2, lo + j * fh + .92, w, 1.2, 'win2' if w > 1.2 else 'win1', r.choice(['live', 'bed', 'kit']), WN, BF); F.box('plain', x - w / 2 - .06, x + w / 2 + .06, lo + j * fh + .80, lo + j * fh + .91, 0, .05, RB, .3, 'ftu', dens=5)
        outer and L > 7 and pipe(c, F, L * .5 / k * 2 * 1.0, lo + .2, top - .1)
    blockwork(c, dict(mat='brick', col=BF, face=face, vc=(.10, .035, .025), roof=lambda c, h, t, a: ('tile', (.105, .066, .046))), regs20(c, [(g(q), H, 2.3) for q in R]))
    passage29(c, [c.pt(PA, -21.3), c.pt(PB_, -21.3), c.pt(PB_, -12.9), c.pt(PA, -12.9)], y + KH, PH, BF)
    for q, out in (((-7.1, -3.4, -22.6, -17.1), -1), ((-24.2, -20.4, -22.4, -17.1), -1), ((8.2, 11.9, -18.6, -13.), -1), ((-5.9, -4.6, -12.95, -11.4), 1)):
        a0, a1, t0, t1 = q; h = H + .75; f, _, lo = c.box4(a0, a1, t0, t1, h, 'brick', BF, dens=(7, 5, 7, 5), y=y); F = f[2] if out < 0 else f[0]; L = F.W; [(z.zone(0, 0, z.W, lo + .55, 'brick', RB), [z.zone(0, lo + j * fh - .12, z.W, lo + j * fh + .02, 'brick', RB) for j in (1, 2)]) for z in f]
        if L > 2: door(c, F, L / 2 - .6, lo + .1, 1.2, 2.15, (.60, .59, .56), 4); [window(c, F, L / 2 - .5, lo + j * fh + .9, 1.0, 1.35, 'win1', 'stair', WN, BF) for j in (1, 2)]; F.box('tile', L / 2 - 1.1, L / 2 + 1.1, lo + 2.5, lo + 2.62, 0, .8, (.105, .066, .046), .4, 'flrtu', dens=6); F.box('plain', -.1, L + .1, 0, lo + .08, 0, 1.2, (.30, .29, .27), .4, 'flrt', dens=5)
        fin(f); pitched(c, f, lo + h, 1.25, 'tile', (.105, .066, .046), .28, 't', vcol=(.10, .035, .025))
    c.b['id'] and pend29(c, (PA, PB_, -23., -10.)); return c
LANDM[1376394199] = l_oml29
# ---- the BP on Great Western Road at Drumry: a low wedge of a canopy edged in green over two rows of pumps, and the shop along the back
def fr29(c, a, b, mid, yb, h, mat, col, dens=7):
    a, b = np.array(a, float), np.array(b, float); F = Frame(c.w, a, b, yb - 1.1 * S, h + 1.1, mat, col, .3, dens); return F if F.N[[0, 2]] @ ((a + b) / 2 - mid) > 0 else Frame(c.w, b, a, yb - 1.1 * S, h + 1.1, mat, col, .3, dens)
def l_bp29(c):
    c.open = lambda *a, **k: True; W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); yb = y + KH; WT, GN, LG, CO = (.68, .69, .67), (.012, .215, .070), (.190, .420, .040), (.40, .39, .37); at = lambda p, h: (float(p[0]), yb + h * S, float(p[1])); l0 = 1.1
    Q = [np.array(p) for p in ((1361.0, 1239.1), (1373.2, 1236.2), (1375.5, 1248.1), (1368.0, 1249.8), (1361.7, 1242.0))]; mid = sum(Q) / len(Q); v0, v1 = 4.55, 5.65
    for i, (a, b) in enumerate(zip(Q, Q[1:] + Q[:1])):
        F = fr29(c, a, b, mid, yb, 7., 'trim', WT); L = F.W; F.box('trim', 0, L, l0 + v0, l0 + v0 + .36, -.1, .02, WT, .2, 'flru', dens=7); F.box('trim', 0, L, l0 + v0 + .36, l0 + v1, -.1, .03, GN, .15, 'flrt', dens=8); F.box('trim', 0, L, l0 + v0 + .36, l0 + v0 + .50, .03, .05, LG, .1, 'ftu', dens=6)
        if L > 8 * S: F.box('trim', L * .5 - .8, L * .5 + .8, l0 + v0 + .42, l0 + v1 + .12, 0, .06, WT, .1, 'flrtu', dens=7); let8(c, F, 'bp', LS, L * .5, l0 + v0 + .56, .62, .07, GN, maxw=1.3, thick=.04)
    for mat, v, col in (('felt', v1 - .04, (.50, .51, .50)), ('trim', v0 + .02, (.60, .60, .59))): W.poly(mat, [at(p, v) for p in Q], col, dens=4, two=True)
    for p in ((1365.3, 1239.6), (1368.9, 1246.4), (1372.9, 1238.0), (1374.3, 1246.2)): p = np.array(p); W.cyl('trim', at(p, -.1), at(p, v0), .15 * S, .15 * S, GN, 8, dens=6); W.solids.append([[float(p[0] + e), float(p[1] + f)] for e, f in ((-.14, -.14), (.14, -.14), (.14, .14), (-.14, .14))])
    A, B = np.array([1365.4, 1239.8]), np.array([1368.8, 1246.2]); G = Frame(W, A, B, yb - .2 * S, 3., 'plain', CO); gl = G.W; G.box('plain', 0, gl, 0, .36, -.5, .5, CO, .5, 'flrtb', dens=6); W.solids.append([list(map(float, G.P(x, 0, d)[[0, 2]])) for x, d in ((0, -.5), (gl, -.5), (gl, .5), (0, .5))])
    for x in (gl * .28, gl * .72):
        G.box('trim', x - .5, x + .5, .36, 2.0, -.28, .28, (.64, .64, .63), .2, 'flrtb', dens=7); G.box('trim', x - .5, x + .5, 1.72, 2.05, -.30, .30, GN, .1, 'flrtb', dens=6)
        for d0, d1 in ((.28, .30), (-.30, -.28)): G.box('trim', x - .38, x + .38, 1.15, 1.62, d0, d1, (.02, .025, .03), 0, 'fb', dens=6)
        [G.box('trim', x - .32 + i * .24, x - .22 + i * .24, .62, 1.08, d0, d0 + .08, k, 0, 'flrtub', dens=4, occ=False) for i, k in enumerate(((.03, .25, .08), (.02, .02, .02), (.03, .25, .08))) for d0 in (.28, -.36)]
    P_ = [(1373.4, 1236.3), (1375.9, 1235.6), (1378.8, 1252.3), (1376.1, 1252.8)]; f = prism8(c, P_, 3.2, 'clad', WT, ('felt', (.2, .2, .2)), y, 7); WF = min(f, key=lambda q: q.N[0]); L = WF.W; glaze(c, WF, L * .10, l0 + .12, L * .52, 2.35, 5, 'imkt', .8, (.16, .17, .18), door=2, lc=COOL, span=3); [q.box('trim', 0, q.W, l0 + 2.55, l0 + 3.25, 0, .10, GN, .2, 'flrtu', dens=7) for q in f]; let8(c, WF, 'shop', LS, L * .36, l0 + 2.70, .40, .12, WT, maxw=3)
    WF.box('trim', L * .68, L * .74, l0, l0 + 1.9, .1, .8, (.50, .02, .03), .1, 'flrt', dens=6); WF.box('trim', L * .78, L * .88, l0, l0 + 1.5, .1, .9, (.05, .20, .42), .1, 'flrt', dens=6); fin(f); W.solids.append([[float(v) for v in p] for p in P_]); c.nosolid = 1; return c
LANDM[203236445] = l_bp29
# ---- beside it, the old self-drive hire: whitewashed brick under a tin roof, with its signs half worn away
def l_sdh29(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = min(q[2] for q in c.b['seg']); WH, RST, r = (.50, .485, .45), (.30, .060, .030), c.r; l0 = 1.1
    P_ = [(float(a), float(b)) for a, b in list(c.b['poly'].simplify(.3).exterior.coords)[:-1]]; f = prism8(c, P_, 3.9, 'brick', WH, ('metal', (.26, .25, .24)), y, 7); W_ = [q for q in f if q.W > 6]
    SF = max(W_, key=lambda q: q.N[2] - q.N[0] * .6 + q.W * .02); L = SF.W; board8(c, SF, L * .18, L * .82, l0 + 3.35, l0 + 3.95, (.055, .052, .05), (('SELF DRIVE HIRE', LS, .5, .25, .34, (.55, .54, .50), dict(max=.86)),), .08); let8(c, SF, 'BOULEVARD MOTORS', LS, L * .5, l0 + 2.65, .46, .03, RST, maxw=L * .78, thick=.012)
    for q in W_: [window(c, q, q.W * p - .6, l0 + 1.3, 1.2, .85, 'win2', 'kit', (.10, .16, .12), WH) for p in ((.3, .7) if q is SF else (.25, .5, .75)) if q.W > 7]; q.zone(0, 0, q.W, l0 + .35, 'plain', (.20, .19, .17))
    far_ = max((q for q in W_ if q is not SF), key=lambda q: q.W); shutterb(c, far_, far_.W * .06, l0 + .1, 2.6, 2.7, (.10, .20, .13)); [q.box('trim', 0, q.W, l0 + 3.82, l0 + 3.98, 0, .1, (.16, .15, .14), .5, 'flrtu', dens=5) for q in f if q is not SF]; fin(f); return c
LANDM[203236444] = l_sdh29
# ---- the hand car wash on Argyll Road: a long low shed in blue and yellow stripes, open at both ends
def l_wash29(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = min(q[2] for q in c.b['seg']); yb = y + KH; BL, YL, WT = (.022, .110, .400), (.620, .360, .020), (.66, .66, .65); l0 = 1.1; u = np.array([.275, -.961]); v = np.array([.961, .275]); C = np.array(c.b['cen']); at = lambda a, b, h: (lambda p: (float(p[0]), yb + h * S, float(p[1])))(C + u * a * S + v * b * S); H = 3.5; X0_, X1_, B0, B1 = -10., 10., -4.1, 4.1
    for b0, b1, sg in ((B0, B0 + .2, -1), (B1 - .2, B1, 1)):
        p, q = C + u * X0_ * S + v * b0 * S, C + u * X1_ * S + v * b0 * S; F = fr29(c, C + u * X0_ * S + v * (b0 if sg < 0 else b1) * S, C + u * X1_ * S + v * (b0 if sg < 0 else b1) * S, C, yb, H, 'vclad', BL, 7); F.lo = l0; n = 14; [F.zone(F.W * i / n, 0, F.W * (i + 1) / n, l0 + H, 'vclad', YL) for i in range(n) if i % 2]; board8(c, F, F.W * .04, F.W * .96, l0 + 2.55, l0 + 3.5, BL, (('HAND CAR WASH', LS, .30, .30, .46, WT, dict(max=.5)), ('VALET CENTRE', LS, .74, .30, .46, WT, dict(max=.4))), .12); F.finish()
        W.poly('vclad', [at(X0_, b1 if sg < 0 else b0, -.3), at(X1_, b1 if sg < 0 else b0, -.3), at(X1_, b1 if sg < 0 else b0, H), at(X0_, b1 if sg < 0 else b0, H)], tuple(.7 * x for x in WT), dens=5, two=True); W.solids.append([list(map(float, C + u * a * S + v * b * S)) for a, b in ((X0_, b0), (X1_, b0), (X1_, b1), (X0_, b1))])
    for v_, col, mat in ((H + .12, (.42, .43, .44), 'metal'), (H - .02, (.50, .50, .50), 'trim')): W.poly(mat, [at(a, b, v_) for a, b in ((X0_ - .2, B0 - .2), (X1_ + .2, B0 - .2), (X1_ + .2, B1 + .2), (X0_ - .2, B1 + .2))], col, dens=4, two=True)
    for a in (X0_ - .2, X1_ + .2): W.poly('trim', [at(a, B0 - .2, H - .45), at(a, B1 + .2, H - .45), at(a, B1 + .2, H + .12), at(a, B0 - .2, H + .12)], BL, dens=6, two=True)
    c.nosolid = 1; return c
LANDM[235517786] = l_wash29
# ---- the way in to the Golden Jubilee: cars draw up under a glazed green roof on stone piers
def l_gjp29(c):
    c.open = lambda *a, **k: True; c.b = dict(c.b, rc=None); W = c.w; y = min(q[2] for q in c.b['seg']); yb = y + KH; ST, GR, GL = (.300, .215, .160), (.030, .115, .085), (.30, .40, .42); at = lambda a, t, h: (lambda p: (float(p[0]), yb + h * S, float(p[1])))(c.pt(a, t)); a0, a1, t0, t1 = bbox(c); H = 4.3; T_ = (t0 + t1) / 2
    for a in np.linspace(a0 + .6, a1 - .6, 4):
        for t in (t0 + .6, t1 - .6):
            p = np.array(c.pt(a, t)); G = Frame(W, np.array(c.pt(a - .5, t)), np.array(c.pt(a + .5, t)), yb - .2 * S, H + .2, 'stone' if 0 else 'rubble', ST); G.box('plain', 0, G.W, 0, H + .2, -.5, .5, ST, .4, 'flrb', dens=7); W.solids.append([list(map(float, c.pt(a + e, t + f))) for e, f in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))])
    for A_, B_ in (((a0, t0), (a1, t0)), ((a1, t0), (a1, t1)), ((a1, t1), (a0, t1)), ((a0, t1), (a0, t0))): F = fr29(c, c.pt(*A_), c.pt(*B_), np.array(c.pt((a0 + a1) / 2, T_)), yb, H + 1, 'plain', ST); F.box('plain', 0, F.W, 1.1 + H, 1.1 + H + .75, -.5, .1, ST, .3, 'flrtub', dens=6); F.box('trim', -.05, F.W + .05, 1.1 + H + .75, 1.1 + H + .92, -.5, .18, GR, .2, 'flrtu', dens=6)
    h0, h1, k = H + .9, H + 3.1, 10
    for t, s in ((t0, 1), (t1, -1)):
        for i in range(k): u0, u1 = a0 + (a1 - a0) * i / k, a0 + (a1 - a0) * (i + 1) / k; W.poly('glass' if 0 else 'trim', [at(u0 + .06, t, h0), at(u1 - .06, t, h0), at(u1 - .06, T_, h1), at(u0 + .06, T_, h1)], GL, dens=5, two=True); W.poly('trim', [at(u0 - .06, t, h0 + .03), at(u0 + .06, t, h0 + .03), at(u0 + .06, T_, h1 + .03), at(u0 - .06, T_, h1 + .03)], (.62, .63, .62), dens=6, two=True)
    for a in (a0, a1): W.poly('trim', [at(a, t0, h0), at(a, t1, h0), at(a, T_, h1)], (.34, .42, .43), dens=5, two=True)
    c.nosolid = 1; return c
LANDM[207923926] = l_gjp29
# ---- and a few that the map sets down partly on the road: eased back to the kerb
def l_lock29(c): c.b = dict(c.b, rc=None); W = c.w; a0, a1, t0, t1 = bbox(c); side = 1 if c.b['d'][0] > 0 or abs(c.b['d'][0]) < .3 and c.b['d'][1] > 0 else -1; y = min(q[2] for q in c.b['seg']); f, _, lo = c.box4(a0, a1, t0, t1, 2.55, 'dash', (.170, .158, .130), dens=(6, 5, 6, 5), y=y); F = max((q for q in f if q.W > 4), key=lambda q: q.N[0] + q.W * .001); n = max(1, round(F.W / 2.75)); w = F.W / n; [door(c, F, w * (i + .5) - 1.1, lo + .02, 2.2, 2.0, (.58, .58, .57), 6, False) for i in range(n)]; fin(f); over(c, f, lo + 2.55, .16, .16, (.135, .125, .105), (.14, .14, .14)); return c
for _i in (1378425083, 1378425084, 1378425085): LANDM[_i] = l_lock29
MOVE29 = {1368102447: (-2.0, 2.4), 507649839: (-2.0, -1.4), 1378425083: (-1.5, 0), 1378425084: (-1.5, 0), 1378425085: (-1.35, 0), 1042582341: (-2.6, .6), 203780806: (-2.0, .3), 507651046: (.95, -1.7), 1387643662: (-.6, -1.8), 1387643673: (-.75, -1.6), 1376394200: (-1.6, -.5), 1368103785: (.8, -1.9), 1076537605: (-.25, -2.2), 647044868: (0, 1.05), 1387643661: (-.2, -1.0), 895577066: (.9, -1.0), 1357880019: (-.9, -.15), 1387078404: (-1.15, .3)}
def _mv29(b, dx, dz):
    from shapely.affinity import translate; b['poly'] = translate(b['poly'], dx, dz); b['cen'] = np.array(b['cen']) + np.array([dx, dz])
for _i, _d in MOVE29.items(): _mv29(B17[_i], *_d)
B17[203236445]['kind'] = 'croof'; B17[235517786]['kind'] = B17[203236444]['kind'] = 'cwork'; B17[207923926]['kind'] = 'croof'      # no front gardens here
