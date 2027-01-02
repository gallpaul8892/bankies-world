"""Is every road open from end to end? Looks at everything solid in the finished tiles and says where something cuts a road in two, or stands on the middle of it.
python3 roadclear.py          lists what is not already known (roadok.txt: pedestrian streets, decks over other roads, the town's edge)
python3 roadclear.py accept   takes what is there now as known"""
import os, sys, pickle
from base import *
import shapely
OKF = os.path.join(HERE, 'roadok.txt')
def solids():
    D = pickle.load(open(TMP + 'solids_all.pkl', 'rb')); seen = set(); G = []
    for S_ in D.values():
        for s in S_:
            k = tuple(round(c, 2) for v in s for c in v[:2])
            if k in seen: continue
            seen.add(k); a = [v[:2] for v in s]; G.append(Polygon(a).buffer(0) if len(a) > 2 else LineString(a).buffer(.03))
    return G
def check(R=.28):
    G = solids(); T = shapely.STRtree(G); cut, mid = [], []
    for r in ROADS:
        l = LineString(np.array(r['line'].coords)[:, :2]); w = r['w']
        if l.length < 5: continue
        rd = l.buffer(w, cap_style=2); near = [G[i] for i in T.query(rd, predicate='intersects')]
        if not near: continue
        f = rd.difference(unary_union(near).buffer(R)); P_ = [g for g in getattr(f, 'geoms', [f]) if g.area > .5]; nm = r['name'] or '-'
        sp = [(min(s), max(s)) for g in P_ for s in [[l.project(Point(c)) for c in g.exterior.coords]]]; best = max((b - a for a, b in sp), default=0)
        if best < l.length - 2 * w - .5 and best < l.length * .97: q = sorted({round(b, 1) for a, b in sp if b < l.length - 1} | {round(a, 1) for a, b in sp if a > 1}); cut.append((r['id'], nm, r['hw'], [tuple(round(float(c), 1) for c in l.interpolate(d).coords[0]) for d in q][:2]))
        core = l.buffer(w * .5, cap_style=2); m = [(round(g.intersection(core).area, 2), tuple(round(float(c), 1) for c in g.intersection(core).centroid.coords[0])) for g in near if g.intersects(core)]; m = [v for v in m if v[0] > .25]
        if m: mid.append((r['id'], nm, r['hw'], max(m)))
    return cut, mid
if __name__ == '__main__':
    cut, mid = check()
    if 'accept' in sys.argv: open(OKF, 'w').write('\n'.join([f'cut {c[0]} {c[1]}' for c in cut] + [f'mid {c[0]} {c[1]}' for c in mid]) + '\n'); print('accepted', len(cut), len(mid)); sys.exit()
    ok = {tuple(l.split()[:2]) for l in open(OKF)} if os.path.exists(OKF) else set(); a = [c for c in cut if ('cut', str(c[0])) not in ok]; b = [c for c in mid if ('mid', str(c[0])) not in ok]
    for t, L in (('ROAD CUT', a), ('IN THE ROAD', b)): [print(t, *c) for c in L]
    print('roadclear:', len(a), 'cut,', len(b), 'with something on them,', len(ok), 'known'); sys.exit(1 if a else 0)
