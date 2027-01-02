# ================================================= Boquhanran Road's pend under the canal: a narrow lane dropping between brick walls, a black hole of a tunnel, the canal over the top (exec'd last in tile.py)
if PENDM is not None:
    _pq = hgt.pendat; BLU, RED_, GIR = (.075, .078, .088), (.215, .095, .060), (.045, .047, .052); PE0, PE1 = hgt.PENDE; PO0, PO1 = hgt.PENDO; PD0, PD1 = hgt.PEND0, hgt.PEND1; PCEIL = 3.25 * S
    _pstrip = lambda d0, d1, o0, o1, st=1.2: Polygon([tuple(_pq(d, o0)) for d in np.linspace(d0, d1, max(2, int((d1 - d0) / st)))] + [tuple(_pq(d, o1)) for d in np.linspace(d1, d0, max(2, int((d1 - d0) / st)))]).buffer(0)
    PLID = _pstrip(PD0, PD1, PO0 - 1.2, PO1 + 1.2); PLANE = _pstrip(PD0 - 1, PD1 + 1, PE0 - .2, PE1 + .2); PAPP = unary_union([_pstrip(8., PD0, -4.2, 3.2), _pstrip(PD1, PENDM.length - 12, -4.2, 3.2)]); _pcan = unary_union([q for q, lv, kd in CWATER if q.distance(PLID) < 1]); _pcd = [d for d in np.arange(PD0, PD1, .25) if _pcan.contains(Point(_pq(d, 0)))]; PCA, PCB = (_pcd[0], _pcd[-1]) if _pcd else (62., 74.); PWL = next((lv for q, lv, kd in CWATER if q.distance(PLID) < 1), 8.9)
    def pendtop(d, o):
        """the ground over the pend: the bank carried straight across from one side to the other"""
        e, w = float(hgt.h1(*_pq(d, PO0 - 1.5))), float(hgt.h1(*_pq(d, PO1 + 1.5))); t = (o - PO0 + 1.5) / (PO1 - PO0 + 3.); return max(e * (1 - t) + w * t, float(hgt.h1(*_pq(d, o))) + .02 if o < PO0 - .9 or o > PO1 + .9 else -99., hgt.pendy(min(max(d, PD0), PD1)) + PCEIL + .34, Y_(PWL) + .06 if min(abs(d - PCA), abs(d - PCB)) < 1.5 else -99.)
    Y_ = lambda m: (m - 57.5) * S
    PDECKS = [dict(p=[[round(float(v), 2) for v in (_pq(d, o)[0], pendtop(d, o) if PO0 < o < PO1 else hgt.h1(*_pq(d, o)) + .02, _pq(d, o)[1])] for o in np.linspace(PO0 - 2.2, PO1 + 2.2, 9)], w=round(w, 2), k='foot', r=round(w, 2)) for d, w in (((PD0 + 1.1 + PCA) / 2, (PCA - PD0 - 1.1) / 2 - .1), ((PD1 - 1.1 + PCB) / 2, (PD1 - 1.1 - PCB) / 2 - .1)) if w > .5]
    _pdd = deckdata
    def deckdata(): return _pdd() + PDECKS
    NOWL = NOWL.union(PLID.buffer(.6)).union(PAPP)
    def _pface(W, mat, a, b, ya0, yb0, ya1, yb1, n, col, dens=6, dirt=.6):
        """an upright piece between two spots on the ground, looking along n"""
        v = [(a[0], ya0, a[1]), (b[0], yb0, b[1]), (b[0], yb1, b[1]), (a[0], ya1, a[1])]; c = np.cross(np.subtract(v[1], v[0]), np.subtract(v[3], v[0])); W.poly(mat, v if c[0] * n[0] + c[2] * n[1] > 0 else v[::-1], col, None, dirt, dens=dens)
    def _pflat(W, mat, v, col, up=True, dens=4, dirt=.5): c = np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0]))[1]; W.poly(mat, v if (c > 0) == up else v[::-1], col, None, dirt, dens=dens)
    def pendwall(s, d0, d1, o, out, top, mat, col, cope=(.20, .185, .165), th=.24, skirt=0.):
        """a wall along the lane at o; out = which way it is from the lane (+1 or -1); top(d) = its height in the world"""
        W = s.w; n_ = max(1, int((d1 - d0) / 1.5)); D = np.linspace(d0, d1, n_ + 1)
        for a, b in zip(D, D[1:]):
            p, q = _pq(a, o), _pq(b, o); m = (p + q) / 2
            if not s.inside(*m): continue
            e = (q - p) / np.linalg.norm(q - p); N = np.array([-e[1], e[0]]) * out; ta, tb = top(a), top(b); ya, yb = hgt.pendy(a) - .35, hgt.pendy(b) - .35; P_, Q_ = p + N * th, q + N * th
            _pface(W, mat, p, q, ya, yb, ta, tb, -N, col); _pface(W, mat, P_, Q_, min(ya, float(hgt.h1(*P_)) - .3), min(yb, float(hgt.h1(*Q_)) - .3), ta, tb, N, col)
            c0, c1, c2, c3 = p - N * .05, q - N * .05, Q_ + N * .05, P_ + N * .05; h = .09; _pface(W, 'plain', c0, c1, ta, tb, ta + h, tb + h, -N, cope, 5); _pface(W, 'plain', c3, c2, ta, tb, ta + h, tb + h, N, cope, 5); _pflat(W, 'plain', [(c0[0], ta + h, c0[1]), (c1[0], tb + h, c1[1]), (c2[0], tb + h, c2[1]), (c3[0], ta + h, c3[1])], cope)
            if skirt: g0, g1 = P_ + N * skirt, Q_ + N * skirt; _pflat(W, 'grass', [(P_[0], ta - .02, P_[1]), (Q_[0], tb - .02, Q_[1]), (g1[0], float(hgt.h1(*g1)) + .03, g1[1]), (g0[0], float(hgt.h1(*g0)) + .03, g0[1])], GCOL['grass'], dens=3)
            W.solids.append([[float(v) for v in k] for k in (p, q, Q_, P_)])
    def pend_things(s):
        if not unary_union([PLID, PAPP]).buffer(6).intersects(s.box): return
        W = s.w; at = lambda d, o, y: (float(_pq(d, o)[0]), y, float(_pq(d, o)[1])); hy = lambda d, o: float(hgt.h1(*_pq(d, o))); py = hgt.pendy
        s.trees[:] = [t for t in s.trees if not (PLID.buffer(1.).contains(Point(t[1], t[2])) or PAPP.buffer(.2).contains(Point(t[1], t[2])))]; s.bush[:] = [t for t in s.bush if not (PLID.buffer(.6).contains(Point(t[1], t[2])) or PAPP.contains(Point(t[1], t[2])))]
        # the lane's walls: blue brick holding up the bank on the way down from the north, red brick round the gardens to the south, a wall and a rail on the railway side
        wt = lambda o, lo=.5: (lambda d: max(hy(d, o), py(d) + lo * S) + .07)
        pendwall(s, 14., PD0, PE1, 1, wt(PE1 + 2.9), 'brick', BLU, skirt=2.5); pendwall(s, PD1, 110., PE1, 1, wt(PE1 + 2.9, .7), 'brick', RED_, (.150, .075, .055), skirt=2.5)
        pendwall(s, 22., PD0, PE0 - .95, -1, lambda d: py(d) + 1.5 * S, 'brick', (.255, .105, .070), (.25, .12, .08)); pendwall(s, PD1, 97., PE0, -1, wt(PE0 - 2.9, .35), 'brick', BLU, skirt=2.5)
        ln = lambda d0, d1, o: [_pq(d, o) for d in np.linspace(d0, d1, max(2, int((d1 - d0) / 2.4)))]
        s.panels('palis', ln(12., PD0 - 3., PE1 + 3.1), 1.9, 2.6); s.panels('rail', ln(20., PD0 - .3, PE0 + .12), 1.1, 2.); s.panels('rail', ln(PD1 + .3, 99., PE0 + .12), 1.1, 2.); s.panels('palis', ln(99., PENDM.length - 14, PE0 - .25), 1.9, 2.6); [s.panels('rail', [_pq(d, PE1 + .12), _pq(d + 1.4, PE1 + .12)], 1.15, 2., (.020, .022, .032), lift=wt(PE1 + 2.9, .7)(d + .7) + .05 - float(s.yoff(*_pq(d + .7, PE1 + .12)))) for d in np.arange(PD1 + 1.2, 109., 1.4)]
        # inside: sooty brick both sides, a flat roof on girders
        D = np.linspace(PD0, PD1, int((PD1 - PD0) / 1.3) + 1)
        for a, b in zip(D, D[1:]):
            if not s.inside(*_pq((a + b) / 2, 0)): continue
            u = _pq(b, 0) - _pq(a, 0); u = u / np.linalg.norm(u); nW = np.array([-u[1], u[0]])
            for o, N in ((PE0, nW), (PE1, -nW)): _pface(W, 'brick', _pq(a, o), _pq(b, o), py(a) - .3, py(b) - .3, py(a) + PCEIL, py(b) + PCEIL, N, (.30, .275, .25)); W.solids.append([[float(v) for v in _pq(a, o)], [float(v) for v in _pq(b, o)]])
            _pflat(W, 'plain', [at(a, PE0, py(a) + PCEIL), at(b, PE0, py(b) + PCEIL), at(b, PE1, py(b) + PCEIL), at(a, PE1, py(a) + PCEIL)], (.26, .25, .24), False)
        for d in np.arange(PD0 + 1.2, PD1 - .5, 2.4):
            if s.inside(*_pq(d, 0)):
                y = py(d) + PCEIL; a, b = d - .11, d + .11; u = _pq(b, 0) - _pq(a, 0); u = u / np.linalg.norm(u); _pface(W, 'trim', _pq(a, PE0), _pq(a, PE1), y - .24, y - .24, y, y, -u, GIR, 4); _pface(W, 'trim', _pq(b, PE0), _pq(b, PE1), y - .24, y - .24, y, y, u, GIR, 4); _pflat(W, 'trim', [at(a, PE0, y - .24), at(b, PE0, y - .24), at(b, PE1, y - .24), at(a, PE1, y - .24)], GIR, False)
        # the two mouths
        for d, sg in ((PD0, -1), (PD1, 1)):
            if not s.inside(*_pq(d, 0)): continue
            u = _pq(d + .6, 0) - _pq(d - .6, 0); u = u / np.linalg.norm(u) * sg; base = py(d); yc = base + PCEIL; lid_ = max(pendtop(d - sg * 1., o) for o in (PE0, 0, PE1)); tp = max(lid_ + .62 * S, yc + 1.0 * S); th = .32; f = lambda o: _pq(d, o) + u * .02; g = lambda o: _pq(d, o) - u * th
            _pface(W, 'brick', f(PE0 - .55), f(PE0), base - .4, base - .4, tp, tp, u, BLU); _pface(W, 'brick', f(PE1), f(PE1 + .55), base - .4, base - .4, tp, tp, u, BLU); _pface(W, 'brick', f(PE0), f(PE1), yc, yc, tp, tp, u, BLU)
            _pface(W, 'trim', f(PE0 - .1) + u * .05, f(PE1 + .1) + u * .05, yc - .05, yc - .05, yc + .48 * S, yc + .48 * S, u, GIR); _pflat(W, 'trim', [(*(lambda q: (q[0], yc - .05, q[1]))(f(PE0) + u * .05),), (*(lambda q: (q[0], yc - .05, q[1]))(f(PE1) + u * .05),), (*(lambda q: (q[0], yc - .05, q[1]))(g(PE1)),), (*(lambda q: (q[0], yc - .05, q[1]))(g(PE0)),)], GIR, False)
            for s_, o0 in ((-1, PE0 - .55), (1, PE1 + .55)):                       # the face runs out to both sides and steps down to the bank
                o1 = o0 + s_ * 2.9; y1 = min(tp, max(hy(d - sg * .4, o1), hy(d + sg * 1.6, o1)) + .5 * S); yb = min(hy(d + sg * 1., o0 + s_), hy(d + sg * 1., o1), base) - .5; _pface(W, 'brick', f(o0), f(o1), yb, yb, tp, y1, u, BLU); _pface(W, 'brick', g(o0), g(o1), yb, yb, tp, y1, -u, BLU); _pface(W, 'brick', f(o1), g(o1), yb, yb, y1, y1, (f(o1) - f(o0)), BLU)
                v = [(*(lambda q, y: (q[0], y, q[1]))(f(o0) + u * .05, tp),), (*(lambda q, y: (q[0], y, q[1]))(f(o1) + u * .05, y1),), (*(lambda q, y: (q[0], y, q[1]))(g(o1) - u * .05, y1),), (*(lambda q, y: (q[0], y, q[1]))(g(o0) - u * .05, tp),)]; _pflat(W, 'plain', v, (.20, .19, .175)); W.solids.append([[float(x) for x in k] for k in (f(o0), f(o1), g(o1), g(o0))])
            _pface(W, 'brick', g(PE0 - .55), g(PE1 + .55), lid_ - .5, lid_ - .5, tp, tp, -u, BLU); c0, c1, c2, c3 = f(PE0 - .55) + u * .06, f(PE1 + .55) + u * .06, g(PE1 + .55) - u * .06, g(PE0 - .55) - u * .06; h = .10; _pflat(W, 'plain', [(q[0], tp + h, q[1]) for q in (c0, c1, c2, c3)], (.20, .19, .175)); _pface(W, 'plain', c0, c1, tp, tp, tp + h, tp + h, u, (.20, .19, .175), 5); _pface(W, 'plain', c3, c2, tp, tp, tp + h, tp + h, -u, (.20, .19, .175), 5)
        # over the top: grass and the towpath, and the bed of the canal where the water crosses
        def top3(p):
            d = float(PENDM.project(Point(p))); q = _pq(d, 0); n = _pq(d, 1) - q; o = float((np.array(p, float) - q) @ n); y = pendtop(min(max(d, PD0 + .05), PD1 - .05), o) + .03; return (float(p[0]), max(y, Y_(PWL) + .09) if _pcan.distance(Point(p)) < 1.3 else y, float(p[1]))
        LT = _pstrip(PD0 + .06, PD1 - .06, PO0 - 2., PO1 + 2., .8).difference(_pcan); PTH = unary_union([P['PATH'], P['TRAIL']]).intersection(LT.buffer(1)).buffer(.1)
        for g_, mt, cl_ in ((LT.difference(PTH), 'grass', GCOL['grass']), (LT.intersection(PTH), 'pave2', GCOL['pave'])):
            for v, t in flat_tri(g_.intersection(s.box.buffer(.03, join_style=2)), .7):
                H3 = [top3(p) for p in v]
                for a, b, c in t: q = [H3[a], H3[b], H3[c]]; W.poly(mt, q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1], cl_, None, .3, dens=3)
    _ppt = paulthings
    def paulthings(s): _ppt(s); pend_things(s)
    _ppp = paulpre
    def paulpre(s):
        _ppp(s)
        if PLID.union(PAPP).intersects(s.big): s.clear.append(PLID.buffer(1.).union(PAPP))
    LAMPX = LAMPX.union(PLID.buffer(2))
