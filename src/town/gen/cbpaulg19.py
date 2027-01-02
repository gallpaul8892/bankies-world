
# ================================================= no wall, rail or hedge stands across a road (exec'd after cbpaulg18.py)
# the railing at a kerb ran on over the mouths of side streets, and a wall laid out by hand could cross a lane: whatever comes here is cut back to both kerbs
_R19 = [r for r in ROADS if not r['br'] and not r['tun'] and r['hw'] != 'pedestrian' and r['line'].length > 3]
_L19 = [LineString(np.array(r['line'].coords)[:, :2]) for r in _R19]; _C19 = [l.buffer(r['w'] * .55, cap_style=2) for r, l in zip(_R19, _L19)]; _W19 = [l.buffer(r['w'] + .14, cap_style=2) for r, l in zip(_R19, _L19)]; _T19 = STRtree(_C19)
_K19 = unary_union([ZONE.buffer(2), MEDP.buffer(.3) if MEDP is not None and not MEDP.is_empty else Polygon(), GRZ18] + ([DECKF['H'].buffer(1)] if DECKF else [])); _P19 = prep(_K19)
def cut19(pts):
    """-> None when it stands clear of the road, else what is left of it"""
    if len(pts) < 2: return None
    l = LineString([(float(p[0]), float(p[1])) for p in pts]); k = _T19.query(l, predicate='intersects')
    if not len(k) or _P19.intersects(l): return None
    if l.intersection(unary_union([_C19[i] for i in k])).length < .25: return None
    g = l.difference(unary_union([_W19[i] for i in k])); return [[np.array(c) for c in z.coords] for z in getattr(g, 'geoms', [g]) if z.length > .6]
_SLIP19 = unary_union([r['line'].buffer(r['w'] + .2, cap_style=2) for r in ROADS if r['id'] == 4416261])
_pan19, _wal19, _hed19 = Tile.panels, Tile.wall, Tile.hedge
def _panel19(s, name, pts, *a, **k):
    if name == 'armco' and len(pts) > 1 and _SLIP19.distance(LineString([(float(p[0]), float(p[1])) for p in pts])) < .01:      # the slip road that dips under the interchange: the barrier above it does not close it
        for z in (lambda g: getattr(g, 'geoms', [g]))(LineString([(float(p[0]), float(p[1])) for p in pts]).difference(_SLIP19)): z.length > .6 and _pan19(s, name, [np.array(c) for c in z.coords], *a, **{j: v for j, v in k.items() if j != 'end'})
        return
    q = None if name in ('armco', 'gate') else cut19(pts)
    if q is None: return _pan19(s, name, pts, *a, **k)
    k.pop('end', None)
    for p in q: _pan19(s, name, p, *a, **k)
def _wall19(s, pts, *a, **k):
    q = cut19(pts)
    if q is None: return _wal19(s, pts, *a, **k)
    for p in q: _wal19(s, p, *a, **k)
def _hedge19(s, p, *a, **k):
    q = cut19(p)
    if q is None: return _hed19(s, p, *a, **k)
    for z in q: _hed19(s, z, *a, **k)
Tile.panels, Tile.wall, Tile.hedge = _panel19, _wall19, _hedge19
