# ================================================= round Stevenson Street, Park Road and St Stephen's: garden walls, hedges, railings, the bowling club's yard (exec'd after cbpaulg19.py)
_SS, _PR, _RA, _SA = 'Stevenson Street', 'Park Road', 'Ramsay Street', 'Second Avenue'; DSH3, DSC3, BLK3, TIM3, GRN3, BRW3 = (.225, .165, .112), (.36, .335, .29), (.020, .020, .022), (.060, .034, .024), (.016, .075, .050), (.215, .105, .070)
# (from, to, side, gap behind the pavement, what, height, and a hedge above or behind, road)
ST30 = [((-213.0, 911.6), (-224.0, 905.6), 'N', .25, 'brh', .42, 1.75, _SS), ((-225.2, 905.0), (-230.0, 902.4), 'N', .25, 'rlk', 1.0, 0, _SS), ((-235.2, 899.6), (-243.6, 895.2), 'N', .3, 'hed', 1.2, 0, _SS), ((-246.8, 893.4), (-253.0, 890.2), 'N', .3, 'hed', 1.35, 0, _SS), ((-256.0, 888.5), (-262.6, 885.0), 'N', .3, 'hed', 1.3, 0, _SS), ((-264.6, 884.0), (-266.4, 883.0), 'N', .3, 'hed', 1.1, 0, _SS), ((-271.0, 880.6), (-274.6, 878.6), 'N', .25, 'crl', .45, 1.0, _SS), ((-275.6, 878.0), (-287.4, 871.6), 'N', .25, 'rub', .5, 1.15, _SS), ((-289.4, 870.5), (-299.5, 865.0), 'N', .25, 'rub', .45, 2.0, _SS),
        ((-215.0, 910.6), (-221.0, 907.2), 'S', .2, 'dsh', .85, 0, _SS), ((-221.0, 907.2), (-230.4, 902.2), 'S', .2, 'dsf', .80, 0, _SS), ((-232.0, 901.3), (-238.4, 897.8), 'S', .3, 'hed', 1.1, 0, _SS), ((-242.6, 895.6), (-262.4, 885.0), 'S', .12, 'ivy', .80, 0, _SS), ((-284.6, 872.9), (-287.4, 871.4), 'S', .25, 'rlk', 1.35, 0, _SS),
        ((-209.0, 889.0), (-217.2, 853.6), 'W', .3, 'hed', 1.65, 0, _PR), ((-218.4, 848.0), (-220.4, 839.0), 'W', .3, 'hed', 1.15, 0, _PR), ((-221.6, 833.0), (-224.4, 814.0), 'W', .3, 'hed', 1.25, 0, _PR),
        ((-206.4, 894.0), (-208.6, 885.6), 'E', .3, 'hed', 1.55, 0, _PR), ((-209.0, 884.0), (-212.0, 872.2), 'E', .3, 'hed', 1.1, 0, _PR), ((-212.6, 869.6), (-213.3, 866.8), 'E', .25, 'blk', .95, 0, _PR), ((-213.4, 866.4), (-216.3, 854.4), 'E', .25, 'bkg', .8, 0, _PR), ((-216.9, 851.8), (-218.6, 845.2), 'E', .25, 'scr', .75, 0, _PR), ((-218.8, 844.4), (-220.9, 835.6), 'E', .25, 'brk', .75, 1.3, _PR),
        ((-196.0, 907.6), (-180.0, 901.0), 'N', .3, 'hed', 1.55, 0, _RA),
        ((-211.6, 919.6), (-216.0, 928.0), 'W', .25, 'dsh', .75, 0, _PR), ((-217.8, 932.0), (-219.0, 934.4), 'W', .25, 'rlk', 1.0, 0, _PR), ((-219.4, 935.2), (-222.0, 940.4), 'W', .3, 'hed', 1.4, 0, _PR), ((-223.6, 943.4), (-228.6, 953.2), 'W', .3, 'hed', 1.3, 0, _PR),
        ((-189.6, 918.9), (-181.6, 926.9), 'N', .3, 'hed', 1.35, 0, _SA), ((-180.8, 927.7), (-177.4, 931.1), 'N', .3, 'rlk', 1.0, 0, _SA), ((-174.2, 934.4), (-166.4, 942.8), 'N', .3, 'hed', 1.3, 0, _SA), ((-165.4, 943.8), (-164.0, 945.3), 'N', .25, 'rlk', 1.1, 0, _SA), ((-161.0, 948.4), (-157.4, 952.0), 'N', .25, 'brk', .75, 0, _SA), ((-156.8, 952.6), (-151.6, 957.8), 'N', .3, 'hed', 1.25, 0, _SA),
        ((-195.6, 914.4), (-158.0, 952.0), 'S', .2, 'chw', .80, 0, _SA), ((-208.4, 916.4), (-215.9, 931.9), 'E', .2, 'chw', .80, 0, _PR), ((-217.9, 935.8), (-223.9, 947.6), 'E', .2, 'chw', .80, 0, _PR), ((-226.8, 953.6), (-231.6, 963.4), 'E', .2, 'chw', .80, 0, _PR)]
SL30G = cached('st30walls', lambda: [(q, k, h, hh) for a, b, sd, gp, k, h, hh, rn in ST30 for q in _edge20(a, b, sd, gap=gp, road=rn)])
def _corner30():
    """the church wall goes round the corner between its two roads"""
    a = [q for q, k, h, hh in SL30G if k == 'chw']; e = [np.array(p) for q in a for p in (q[0], q[-1])]; p = min(e, key=lambda v: np.hypot(*(v - np.array([-196.5, 916.5])))); q = min(e, key=lambda v: np.hypot(*(v - np.array([-205.5, 919.]))) if np.hypot(*(v - p)) > .5 else 1e9); m = (p + q) / 2 + np.array([0., -.35]); return [(list(map(np.array, chaikin([tuple(p), (p[0] * .7 + q[0] * .3, p[1] * .7 + q[1] * .3 - .7), (p[0] * .3 + q[0] * .7, p[1] * .3 + q[1] * .7 - .7), tuple(q)], 2))), 'chw', .80, 0)]
SL30G = SL30G + _corner30()
NOWL = NOWL.union(unary_union([LineString(q).buffer(1.7) for q, k, h, hh in SL30G] + [Polygon([(-241.5, 899.), (-286, 875.5), (-286., 877.5), (-266, 889.), (-266., 895.), (-244., 903.)])])); NOWP = NOWP.union(unary_union([LineString(q).buffer(2.2) for q, k, h, hh in SL30G]))
def _sgates():
    global OKL
    z = OKL; OKL = [v for v in SL30G if v[1] not in ('ivy', 'chw', 'dsf')]
    try: return _okgates()
    finally: OKL = z
SG30 = [p for p in _sgates() if not (-221.5 < p.x < -214 and 905 < p.y < 913)]
_SR30 = unary_union([r['line'] for r in ROADS if r['name'] in (_SS, _PR, _RA, _SA) and r['line'].distance(Point(-215, 905)) < 130])
_SO30 = lambda z, d: [np.array(v) for v in max((z.parallel_offset(d, e) for e in ('left', 'right')), key=lambda o: o.distance(_SR30)).coords]
def railk30(s, p, h, lift=0., post=3.4, tall=.35):
    """black bars with a heavier, pointed post every few metres"""
    _pan8(s, 'rail', p, h, 2., BLK3, lift=lift); z = LineString([tuple(v) for v in p]); n = max(1, round(z.length / (post * S)))
    for i in range(n + 1):
        v = np.array(z.interpolate(z.length * i / n).coords[0])
        if s.inside(*v): y = float(s.yoff(*v)); A = lambda e: np.array([v[0], y + e * S, v[1]]); s.w.cyl('trim', A(-.03), A(lift / S + h + tall), .032 * S, .032 * S, BLK3, 6, dens=5); s.w.cyl('trim', A(lift / S + h + tall), A(lift / S + h + tall + .13), .05 * S, .004 * S, BLK3, 6, dens=5)
def screen30(s, p, h):
    """pierced white concrete blocks between low brick piers"""
    z = LineString([tuple(v) for v in p]); n = max(1, round(z.length / (.42 * S))); W = s.w
    for i in range(n):
        a, b = np.array(z.interpolate(z.length * i / n).coords[0]), np.array(z.interpolate(z.length * (i + 1) / n).coords[0]); m = (a + b) / 2
        if not s.inside(*m): continue
        y = float(s.yoff(*m)); at = lambda t, e: np.array([a[0] + (b[0] - a[0]) * t, y + e * S, a[1] + (b[1] - a[1]) * t])
        for j in range(2): v0 = .32 + j * .41; c_ = (.58, .58, .55); [W.cyl('plain', at(*u), at(*w_), .035 * S, .035 * S, c_, 4, dens=4) for u, w_ in (((0, v0), (1, v0)), ((0, v0 + .40), (1, v0 + .40)), ((0, v0), (0, v0 + .4)), ((0, v0), (1, v0 + .4)), ((1, v0), (0, v0 + .4)))]
_dbp = lambda a, t: tuple(np.array((-258.2, 902.8)) + np.array((-.87, -.48)) * a * S + np.array((.48, -.87)) * t * S); _dbb = lambda a0, a1, t0, t1: Polygon([_dbp(a0, t0), _dbp(a1, t0), _dbp(a1, t1), _dbp(a0, t1)])
_BL30 = P['BL'].intersection(sbox(-310, 850, -230, 930)); YARD30 = unary_union([_dbb(-13., -10.6, 7.5, 19.), _dbb(-10.8, 10.8, 12., 19.), _dbb(10.6, 14.2, -7., 19.), _dbb(14.1, 54., 15.4, 19.)]).difference(_BL30); ROUGH30 = _dbb(14.1, 54., 11.2, 15.5).difference(_BL30)
SLB30 = [LineString([_dbp(-12.4, 13.9), _dbp(11.5, 13.9), _dbp(12.6, 12.4), _dbp(12.6, -5.8)]).buffer(.42, cap_style=2), LineString([_dbp(5.1, 12.2), _dbp(5.1, 13.9)]).buffer(.5, cap_style=2)]; SLB30 = unary_union(SLB30)
GRN30 = Polygon([(-289.4, 879.6), (-266.9, 891.6), (-277.4, 915.4), (-300.4, 903.4)]); RNG30 = GRN30.buffer(1.15, join_style=2).difference(GRN30.buffer(.12, join_style=2)); DIT30 = GRN30.buffer(.12, join_style=2).difference(GRN30.buffer(-.12, join_style=2))
CHP30 = [Polygon([(-215.6, 934.6), (-217.4, 938.0), (-206.3, 945.6), (-203.4, 941.2)]), Polygon([(-202.4, 938.6), (-206.6, 945.2), (-208.2, 944.2), (-204.2, 937.6)])]; CHP30 = unary_union(CHP30)
CHG30 = Polygon([(-210.5, 914.), (-196., 911.), (-160., 950.), (-170., 962.), (-186., 940.), (-205., 940.), (-210., 949.), (-220., 944.)])
PVC30 = Polygon([(-199.2, 918.4), (-205.0, 918.8), (-208.5, 921.), (-209., 915.), (-203., 911.5), (-196., 914.)]).difference(LineString([tuple(v) for v in SL30G[-1][0]]).buffer(.1)); PVC30 = max(getattr(PVC30, 'geoms', [PVC30]), key=lambda g: -g.distance(Point(-203, 913)) * 100 + g.area)
def g30pre(s):
    for g, k, col, z in ((YARD30.difference(SLB30), 'chips', (.320, .130, .088), -2), (ROUGH30.difference(SLB30).difference(RNG30), 'chips', (.185, .165, .140), -2), (SLB30, 'slab', (.25, .245, .23), -1), (RNG30, 'mono', (.34, .335, .32), -2), (DIT30, 'mono', (.20, .19, .17), -1.5), (GRN30.buffer(-.12, join_style=2), 'grass', (.118, .180, .050), -2), (CHP30, 'slab', (.215, .135, .100), -2), (PVC30, 'pave', (.20, .19, .175), -2)):
        if g.intersects(s.big): s.clear.append(g); s.surf.append((k, _rest(g), col, z))
_pre301 = paulpre
def paulpre(s): _pre301(s); g30pre(s)
def g30things(s):
    for q, k, h, hh in SL30G:
        l = LineString([tuple(v) for v in q])
        if not l.buffer(4).intersects(s.box): continue
        gt = [] if k in ('ivy', 'chw', 'dsf') else [p.buffer(.62) for p in SG30]
        for z in (lambda g: getattr(g, 'geoms', [g]))(offroad(l).difference(unary_union(gt + [Point(0, 1e5)]))):
            if z.length < .6: continue
            p = [np.array(v) for v in z.coords]; rr = random.Random(int(p[0][0] * 7)); u = (p[-1] - p[0]) / np.linalg.norm(p[-1] - p[0])
            if k == 'rub': _wal8(s, p, h, .42, 'rubble2', RUB, RUC)
            elif k == 'brk': _wal8(s, p, h, .3, 'brick', BRW3, tuple(.85 * v for v in BRW3)); [_pie8(s, e, u, h + .22, 'brick', BRW3, .42) for e in (p[0], p[-1])]
            elif k == 'brh': _wal8(s, p, h, .32, 'brick', (.155, .082, .058), (.13, .075, .055)); hh and _hed8(s, _SO30(z, .28), hh, rr); hh = hh if 0 else hh
            elif k == 'bkg': _wal8(s, p, h, .3, 'brick', (.245, .092, .058), (.20, .08, .055)); _pan8(s, 'rail', p, .32, 2., GRN3, lift=h * S); [_pie8(s, e, u, h + .55, 'brick', (.245, .092, .058), .48) for e in (p[0], p[-1])]
            elif k == 'blk': _wal8(s, p, h, .24, 'plain', (.37, .355, .32), (.33, .32, .29)); [_pie8(s, e, u, h + .2, 'plain', (.37, .355, .32), .36) for e in (p[0], p[-1])]
            elif k == 'scr': _wal8(s, p, .30, .22, 'brick', BRW3, BRW3); screen30(s, p, h); m = LineString([tuple(v) for v in p]); [_pie8(s, np.array(m.interpolate(m.length * t).coords[0]), u, h + .45, 'brick', BRW3, .36) for t in np.linspace(0, 1, max(2, round(m.length / 1.9)))]
            elif k == 'hed': _hed8(s, p, h, rr)
            elif k == 'rlk': railk30(s, p, h)
            elif k == 'crl': _wal8(s, p, h, .26, 'harl', (.42, .385, .30), (.40, .37, .30)); railk30(s, p, .55, h * S, 2.6, .05)
            elif k == 'dsh': _wal8(s, p, h, .24, 'dash', DSH3, DSC3)
            elif k == 'dsf': _wal8(s, p, h, .24, 'dash', DSH3, DSC3); _pan8(s, 'tim', p, 1.15, 1.8, TIM3, lift=(h + .04) * S)
            elif k == 'chw': _wal8(s, p, h, .36, 'brick', (.190, .112, .080), (.30, .27, .23)); _pan8(s, 'rail', p, .78, 2., (.028, .028, .030), lift=h * S)
            elif k == 'ivy':                                            # artificial ivy over the front of a low wall, a black coping, black bars with tall posts
                _wal8(s, p, h, .30, 'plain', (.022, .060, .028), (.030, .030, .032)); railk30(s, p, 1.0, (h + .06) * S, 3.0, .32); o = [np.array(v) for v in min((z.parallel_offset(.15, e) for e in ('left', 'right')), key=lambda o: o.distance(_SR30)).coords]; r2 = random.Random(5); W = s.w; zz = LineString([tuple(v) for v in o]); n = int(zz.length / .045)
                for i in range(n):                                     # leaves, a few colours of green with a touch of purple
                    v = np.array(zz.interpolate((i + r2.random()) * zz.length / n).coords[0])
                    if not s.inside(*v): continue
                    y = float(s.yoff(*v)); nn = np.array([-u[1], u[0]]); nn = nn if LineString([tuple(v), tuple(v + nn * .3)]).distance(_SR30) < Point(v).distance(_SR30) - .2 else -nn
                    for j in range(7):
                        e = (j + r2.random()) / 7 * (h - .02); w = r2.uniform(.055, .095) * S; a_ = r2.uniform(0, 6.28); c3_ = np.array([v[0], y + e * S, v[1]]) + np.array([nn[0], 0, nn[1]]) * r2.uniform(.01, .07) * S; U3 = np.array([u[0], 0, u[1]]); d1 = (U3 * math.cos(a_) + Y * math.sin(a_)) * w; d2 = (-U3 * math.sin(a_) + Y * math.cos(a_)) * w; t_ = np.array([nn[0], .5, nn[1]]) * w * r2.uniform(.1, .7); col = r2.choice([(.030, .130, .052), (.045, .175, .068), (.022, .095, .042), (.060, .190, .085), (.085, .065, .110)]); q_ = [c3_ - d1 + t_, c3_ - d2, c3_ + d1 + t_, c3_ + d2]; n_ = np.cross(q_[1] - q_[0], q_[2] - q_[0]); q_ = q_ if n_[0] * nn[0] + n_[2] * nn[1] > 0 else q_[::-1]; W.poly('trim', q_, col, dens=2, dirt=.2)
            if hh and k != 'brh': _hed8(s, _SO30(z, .55), hh, rr)
    # the open ground beside the green: posts with sagging wire along the pavement, and mesh site fencing set back from it
    pa = [_dbp(12.6, 15.1), _dbp(22., 15.5), _dbp(34., 15.7), _dbp(53., 15.7)]
    if LineString(pa).buffer(5).intersects(s.box):
        W = s.w; m = LineString(pa); n = 17; Q = [np.array(m.interpolate(m.length * i / n).coords[0]) for i in range(n + 1)]; yy = [float(s.yoff(*v)) for v in Q]
        for i, (v, y) in enumerate(zip(Q, yy)):
            if s.inside(*v): W.cyl('bark' if 'bark' in MATS_ else 'plain', np.array([v[0], y - .05, v[1]]), np.array([v[0] + .03, y + 1.35 * S, v[1]]), .07 * S, .06 * S, (.14, .115, .085), 6, dens=4)
            if i < n and s.inside(*((v + Q[i + 1]) / 2)): [W.cyl('trim', np.array([v[0], y + e * S, v[1]]), np.array([Q[i + 1][0], yy[i + 1] + e * S, Q[i + 1][1]]), .008 * S, .008 * S, (.20, .20, .195), 3, dens=2) for e in (.3, .65, 1.0, 1.28)]
        W.solids.extend([[list(map(float, a)), list(map(float, b))] for a, b in zip(Q, Q[1:])]); heras(s, np.array(_dbp(15.5, 12.6)), np.array(_dbp(33., 12.2)))
    # benches and the little shelter by the green
    for p_, u_ in (((-283.0, 881.6), (.88, .47)), ((-274.0, 886.4), (.88, .47)), ((-271.0, 904.4), (.40, -.92))): s.inside(*p_) and s.w.put('bench', (p_[0], s.gy(*p_), p_[1]), np.array(u_), S, S, n=0.)
    for v in (SL30G[-1][0][0], SL30G[-1][0][-1]): _pie8(s, np.array(v), np.array((.7, .7)) if v[0] > -202 else np.array((.45, -.89)), 1.05, 'brick', (.190, .112, .080), .58)
    # gates: standing open, so that you can walk in to the church
    for (pa_, pb_), d_, w_ in ((((-212.8, 933.5), (-214.8, 937.4)), (.79, .61), 1.9), (((-220.8, 949.2), (-223.9, 955.1)), (.88, .47), 2.3)):
        d_ = np.array(d_); en = [np.array(p) for q, k, h, hh in SL30G if k == 'chw' for p in (q[0], q[-1])]; t = np.array([-d_[1], d_[0]])
        for sg, b in ((1, pa_), (-1, pb_)):
            b = min(en, key=lambda v: np.hypot(*(v - np.array(b)))) + (np.array(pb_) - np.array(pa_)) * sg * .02; _pie8(s, b, t, 1.55, 'brick', (.245, .130, .085), .62); _pan8(s, 'rail', [b + d_ * .25, b + d_ * (w_ * .95) * S], 1.35, 2., (.028, .028, .030))
            if sg < 0 and w_ < 2 and s.inside(*b): y = float(s.yoff(*b)); f = -d_ * .36 * S; A = lambda a, e: np.array([b[0] + f[0] + t[0] * a * S, y + e * S, b[1] + f[1] + t[1] * a * S]); q = [A(-.24, .62), A(.24, .62), A(.24, 1.38), A(-.24, 1.38)]; n_ = np.cross(q[1] - q[0], q[2] - q[0]); q = q if n_[0] * f[0] + n_[2] * f[1] > 0 else q[::-1]; s.w.poly('trim', q, (.30, .035, .030), dens=6, two=True)
    # double yellow lines up the south side of Stevenson Street
    for r in ROADS:
        if r['name'] != _SS or not r['line'].buffer(6).intersects(s.box): continue
        l, w = r['line'], r['w']; d = 4.5
        while d < l.length - 14.:
            p, u, n = off(l, d + .6); sg = 1 if n[1] > 0 else -1; k = p + n * sg * (w + .28)
            if s.pp.contains(Point(k)): stripe(s, l, d, d + 1.2, sg * (w - .20), .055, (.50, .33, .06), wear=.45); stripe(s, l, d, d + 1.2, sg * (w - .36), .055, (.50, .33, .06), wear=.45)
            d += 1.2
    for r in ROADS:                                                            # the broken line up the middle of Park Road
        if r['id'] != 200036857 or not r['line'].buffer(6).intersects(s.box): continue
        d = 9.
        while d < r['line'].length - 6: stripe(s, r['line'], d, d + 1.9, 0, .085, (.56, .56, .54), wear=.55); d += 4.9
    # the warning sign for the humps
    v = np.array((-224.6, 908.0))
    if s.inside(*v):
        W = s.w; y = float(s.yoff(*v)); u = np.array((.47, -.88)); f = np.array((.88, .47)); A = lambda a, e, o=.05: np.array([v[0] + u[0] * a * S + f[0] * o * S, y + e * S, v[1] + u[1] * a * S + f[1] * o * S]); W.cyl('trim', A(0, 0, 0), A(0, 2.95, 0), .04 * S, .04 * S, (.40, .41, .42), 7, dens=5); W.solids.append([[v[0] - .05, v[1]], [v[0] + .05, v[1]]])
        def face_(q, col, o): q = [A(a, e, o) for a, e in q]; n_ = np.cross(q[1] - q[0], q[2] - q[0]); q = q if n_[0] * f[0] + n_[2] * f[1] > 0 else q[::-1]; W.poly('trim', q, col, dens=8)
        face_([(-.38, 2.42), (.38, 2.42), (0, 3.09)], (.52, .02, .025), .06); face_([(-.27, 2.49), (.27, 2.49), (0, 2.96)], (.62, .62, .61), .07); face_([(-.17, 2.55), (.17, 2.55), (.09, 2.63), (0, 2.68), (-.09, 2.63)], (.02, .02, .02), .08); face_([(-.33, 2.02), (.33, 2.02), (.33, 2.36), (-.33, 2.36)], (.62, .62, .61), .06); face_([(-.26, 2.22), (.26, 2.22), (.26, 2.28), (-.26, 2.28)], (.03, .03, .03), .07); face_([(-.2, 2.10), (.2, 2.10), (.2, 2.16), (-.2, 2.16)], (.03, .03, .03), .07); q = [A(-.38, 2.42, -.01), A(.38, 2.42, -.01), A(0, 3.09, -.01)]; W.poly('trim', q, (.30, .31, .32), dens=5, two=True)
_thg301 = paulthings
def paulthings(s): _thg301(s); g30things(s)
# ---- the trees: two dark firs on the church's corner, clipped yews at the gate, the big evergreen in front of the cottages
TR30 = [(5, -201.6, 922.8, 11.5), (8, -198.0, 925.6, 7.5), (7, -210.6, 932.6, 3.2), (7, -213.2, 941.0, 3.2), (1, -207.0, 877.6, 9.5), (3, -226.5, 961.0, 11.0), (5, -276.5, 919.6, 9.5), (5, -281.0, 921.0, 8.0), (8, -289., 914.5, 10.)]
_nat30 = nature
def nature(s):
    _nat30(s); cx = [Polygon([(-216, 936), (-207, 942), (-211, 951), (-220, 946)])]
    s.trees = [t for t in s.trees if t[0] == 8 and not CHG30.contains(Point(t[1], t[2])) or t[0] != 8 and not CHG30.contains(Point(t[1], t[2])) and not GRN30.buffer(1.5).contains(Point(t[1], t[2])) and not YARD30.buffer(.8).contains(Point(t[1], t[2]))]
    for k, x, z, h in TR30:
        if s.inside(x, z): s.trees = [t for t in s.trees if math.hypot(t[1] - x, t[2] - z) > 2.2]; s.trees.append((k, x, z, h))
