// ============================================================ the storybook village: the places, the map, the traffic and the quiz that belong to it
// (everything a town of its own would bring with it instead: see the kit's 04-outdoors.js)
const PLACES = [
  { id: 'dunti', n: 'The Duntiglennan', x: -20, z: 2, r: 12, f: 'Known to everyone as the Dunti. It’s quiz night.', tp: [roomDoors.dunti.x + 1, roomDoors.dunti.z + 2.2, 3.4], room: 1 },
  { id: 'tavern', n: 'The Village Tavern', x: -86, z: 20, r: 13, f: 'The sandstone pub on the corner of Morrison Street. Live music tonight.', tp: [roomDoors.tavern.x + .6, roomDoors.tavern.z + 2.2, 3.4], room: 1 },
  { id: 'stmarys', n: 'St Mary’s Church', x: -12, z: -91, r: 19, f: 'There’s been a church here since 1841. This one opened in 1954.', tp: [-28.500, -85.500, 1.89], room: 1 },
  { id: 'tree', n: 'The Village Tree', x: TREE.x, z: TREE.z, r: 13, f: 'Hot chocolate on the left, tablet on the right.', tp: [9, 8, .56] },
  { id: 'west', n: 'Duntocher West Church', x: -101, z: 46, r: 13, f: 'Built in 1822, the oldest kirk in the village.', tp: [-106, 34, .1] },
  { id: 'glenhead', n: 'Glenhead Park', x: 39, z: -150, r: 24, f: 'Home of Duntocher Hibernian from 1929.', tp: [41, -136, 3.1] },
  { id: 'bridge', n: 'The Roman Bridge', x: BRIDGE.x, z: BRIDGE.z, r: 9, f: 'The Antonine Wall crossed the burn here. The bridge itself dates from the 1700s.', tp: [212, -78, .5] },
  { id: 'trinity', n: 'Duntocher Trinity Church', x: 236, z: -12, r: 13, f: 'The first church in Scotland rebuilt after the Blitz.', tp: [224, -10, 1.7] },
  { id: 'memorial', n: 'The War Memorial', x: 230, z: -45, r: 6, f: 'Put up in 1951, beside the site of the Roman bathhouse.', tp: [225, -49, .8] },
  { id: 'fort', n: 'Golden Hill', x: 318, z: 6, r: 14, f: 'A Roman fort stood up here, on the edge of the empire.', tp: [308, -6, .8] },
  { id: 'play', n: 'The Roman Playpark', x: 286, z: -58, r: 11, f: 'Centurions under 12 only.', tp: [277, -50, 2.4] },
  { id: 'fields', n: 'Duntiglennan Fields', x: -174, z: -481, r: 46, f: 'Highland cows, a long view, and the best sledging in Duntocher.', tp: [-97, -443, -1.95] },
  { id: 'goldenhill', n: 'The Goldenhill Bar', x: LE.goldenhill[0], z: LE.goldenhill[1], r: 14, f: 'Cream walls, a long black sign, and karaoke in the function suite.', tp: [roomDoors.goldenhill.x - .5, roomDoors.goldenhill.z + 1.8, 2.8], room: 1 },
  { id: 'cross', n: 'Hardgate Cross', x: 655, z: -52, r: 26, f: 'A crossroads since the monks came through in the 1200s. Now it’s the shops.', tp: [640, -46, 1.9] },
  { id: 'hall', n: 'Hardgate Hall', x: LE.hall[0], z: LE.hall[1], r: 15, f: 'Opened as the Free Church in 1845. Look for the turrets.', tp: [LE.hall[0] - 1, LE.hall[1] + 15.5, 3.1] },
  { id: 'kirk', n: 'Faifley Parish Church', x: LE.kirk[0], z: LE.kirk[1] - 8, r: 20, f: 'Known as the White Church, and you can see why.', tp: [LE.kirk[0] - 3, LE.kirk[1] - 22, .1] },
  { id: 'skate', n: 'Faifley Skate Park', x: LE.skate[0], z: LE.skate[1], r: 15, f: 'Two ramps and one very confident snowman.', tp: [LE.skate[0] + 1, LE.skate[1] + 11, 3] },
  { id: 'stone', n: 'The Cup and Ring Stone', x: LE.stone[0], z: LE.stone[1], r: 13, f: 'Carved about 5,000 years ago, up in Auchnacraig Park.', tp: [LE.stone[0] + 2, LE.stone[1] + 10, 3] },
  { id: 'joseph', n: 'St Joseph’s Church', x: LE.joseph[0], z: LE.joseph[1], r: 21, f: 'Swept roofs, tan brick, and the tallest cross in Faifley.', tp: [LE.joseph[0] - 18, LE.joseph[1] + 4, 1.9] },
  { id: 'family', n: 'The Faifley Family', x: LE.statue[0], z: LE.statue[1], r: 14, f: 'A steel family under a steel arch, where Faifley Road begins.', tp: [LE.statue[0] - 2, LE.statue[1] + 10, 2.9] },
  { id: 'golf', n: 'The Golf Course', x: LE.golf[0], z: LE.golf[1], r: 24, f: 'Every ball’s a snowball tonight.', tp: [LE.golf[0] + 4, LE.golf[1] + 24, 3.3] }
];
const QUIZ = [
  ['Which Roman wall ran through Duntocher?', ['Hadrian’s Wall', 'The Antonine Wall', 'The Gask Ridge'], 1, 'The Antonine Wall. You can still see its stone base on Golden Hill.'],
  ['What was odd about Duntocher’s Roman fort?', ['It had no south gate', 'It was built of brick', 'It was round'], 0, 'It’s the only fort on the wall without a south gate.'],
  ['What ran up from Clydebank to Duntocher from 1925 until 1949?', ['A canal boat', 'A tram', 'A cable car'], 1, 'The tram. A bus took over in 1949.'],
  ['Which hills rise to the north of the village?', ['The Campsie Fells', 'The Pentland Hills', 'The Kilpatrick Hills'], 2, 'The Kilpatricks. You can see them from Duntiglennan Fields.'],
  ['When did today’s St Mary’s Church open?', ['1841', '1954', '1978'], 1, '1954. The one before it was lost in the Blitz.']
];
for (const [id, l] of [['dunti', 'Go into the Dunti'], ['tavern', 'Go into the Tavern'], ['church', 'Go into St Mary’s'], ['goldenhill', 'Go into the Goldenhill']]) interact.push({ x: roomDoors[id].x, z: roomDoors[id].z, r: 2.7, label: l, fn: () => enter(id) });
interact.push({ x: -177, z: -497, r: 3.6, label: 'Grab a sledge', fn: () => mount(), when: () => !pl.sled });
function paintVillage(w) {
  const s = 2, c = document.createElement('canvas'); c.width = MB.w * s; c.height = MB.h * s; const g = c.getContext('2d'); g.scale(s, s); g.translate(-MB.x, -MB.z); g.lineCap = g.lineJoin = 'round'; g.fillStyle = '#e6ecfc'; g.fillRect(MB.x, MB.z, MB.w, MB.h);
  g.fillStyle = '#cfe3da'; g.beginPath(); g.ellipse(362, -10, 112, 74, 0, 0, TAU); g.fill(); g.fillStyle = '#dbe9dd'; g.beginPath(); g.roundRect(-278, -536, 176, 106, 14); g.fill(); g.fillStyle = '#bfd9cf'; for (const [x, z, w, h, r] of [[39, -150, 46, 28, -.22], [2, 62, 48, 30, 0], [92, 50, 26, 44, 0]]) { g.save(); g.translate(x, z); g.rotate(-r); g.fillRect(-w / 2, -h / 2, w, h); g.restore(); }
  for (const B of BURNS) line(g, B.p, '#86a6ea', B === BURN ? 6 : 4.500); g.fillStyle = '#d3e8dc'; g.beginPath(); g.ellipse(1190, 45, 330, 66, .02, 0, TAU); g.fill(); g.beginPath(); g.ellipse(1150, -140, 190, 78, .1, 0, TAU); g.fill(); for (const r of ROADS) line(g, r.path.p, '#aab4dc', r.w + 3); for (const r of ROADS) line(g, r.path.p, r.w > 7.2 ? '#ffd98a' : r.w > 6.1 ? '#fff0c9' : '#ffffff', r.w); for (const f of FOOT) { g.setLineDash([2, 3.5]); line(g, f.p, '#a08bb8', 1.4); g.setLineDash([]); }
  g.fillStyle = '#b9a9c8'; for (const [x, z, w = 10, d = 8, r = 0] of homes) { g.save(); g.translate(x, z); g.rotate(-r); g.fillRect(-w / 2, -d / 2, w, d); g.restore(); } g.fillStyle = '#8d1737'; for (const [x, z, w, h, r] of [[-20, -1, 14, 10, .3], [-46, 7, 38, 9, .3], [-87, 17, 13, 10, .26], [3, -96, 14, 32, -1.247], [241, -14, 11, 24, -1.57], [-101, 48, 12, 11, .26], ...Object.values(LE).filter(q => q.length > 2)]) { g.save(); g.translate(x, z); g.rotate(-r); g.fillRect(-w / 2, -h / 2, w, h); g.restore(); } for (const t of trees) if (t.s > .6) { g.fillStyle = '#7fae9c'; g.beginPath(); g.arc(t.x, t.z, 1.9 * t.s, 0, TAU); g.fill(); }
  g.fillStyle = '#4b5590'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 7px ' + SANS; const named = new Set(); for (const r of ROADS) { if (r.ring || !r.n || r.path.len < 58 || named.has(r.n)) continue; named.add(r.n); g.font = (r.w > 6.1 ? '800 8px ' : '700 6.5px ') + SANS; const q = r.path.at(r.path.len * ({ 'Dumbarton Road': .62, 'Beeches Road': .42, 'Farm Road': .3, 'Breval Crescent': .4, 'Chapel Road': .5 }[r.n] || .5)); g.save(); g.translate(q.x, q.z); let a = Math.atan2(q.dz, q.dx); if (Math.abs(a) > Math.PI / 2) a += Math.PI; g.rotate(a); g.strokeStyle = '#ffffffe0'; g.lineWidth = 2; g.strokeText(r.n, 0, 0); g.fillText(r.n, 0, 0); g.restore(); }
  w.append(c);
}
const [EASTB, WESTB] = (() => {
  const by = n => ROADS.find(r => r.n === n).path.p, ring = by('Hardgate Roundabout'), xs = ring.map(p => p[0]), zs = ring.map(p => p[1]), cx = (Math.min(...xs) + Math.max(...xs)) / 2, cz = (Math.min(...zs) + Math.max(...zs)) / 2;
  const arc = s => { const o = []; for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + s * i / 8 * Math.PI; o.push([cx + Math.sin(a) * 20, cz - Math.cos(a) * 20]); } return o; }, m = MAIN.p.filter(p => (p[1] < 77 || p[0] > -270) && p[0] < cx - 25), gw = by('Great Western Road').filter(p => p[0] < -295), gr = by('Glasgow Road').filter(p => p[0] > cx + 25), gl = [...gr, ...by('Duntocher Road').filter(p => p[0] > gr[gr.length - 1][0] + 1 && p[0] < W.x + W.w - 4)];
  return [1, -1].map(s => new Path([...gw, ...m, ...arc(s), ...gl], 6));
})();
// the Faifley circle: up Glasgow Road, round by the arch, and back down Faifley Road
const LOOP = (() => {
  const by = n => ROADS.find(r => r.n === n).path.p, ring = by('Hardgate Roundabout'), cx = 600, cz = -64, away = p => Math.hypot(p[0] - cx, p[1] - cz) > 25, gr = by('Glasgow Road').filter(away), fr = by('Faifley Road').filter(away), f2 = fr.slice(); if (Math.hypot(f2[0][0] - cx, f2[0][1] - cz) < Math.hypot(f2[f2.length - 1][0] - cx, f2[f2.length - 1][1] - cz)) f2.reverse();
  const arc = (a0, a1) => { const o = [], n = Math.max(3, Math.round(Math.abs(a1 - a0) / .35)); for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n); o.push([cx + Math.sin(a) * 20, cz - Math.cos(a) * 20]); } return o; };
  return [new Path([...gr, ...f2, ...arc(.12, Math.PI / 2 - .1)], 6), new Path([...gr, ...f2, ...arc(-.12, -Math.PI * 1.5 + .1)], 6)];
})();
function trafficStep(dt) {
  if (pl.room) return; for (const T of traffic) {
    const p = T.path || (T.path = T.loop ? LOOP[T.dir > 0 ? 0 : 1] : T.dir > 0 ? EASTB : WESTB); let stop = false; const q0 = p.at(T.s), hx = q0.dx * T.dir, hz = q0.dz * T.dir, ox = hz * 1.95, oz = -hx * 1.95, x = q0.x + ox, z = q0.z + oz; const rx = pl.x - x, rz = pl.z - z, f = rx * hx + rz * hz, sd = Math.abs(rx * hz - rz * hx); if (f > 0 && f < T.len / 2 + 8 && sd < T.hw + 1.1 && pl.y < H(pl.x, pl.z) + 2) stop = true; for (const O of traffic) if (O !== T && O.path !== p && O.path) { const ex = O.grp.position.x - x, ez = O.grp.position.z - z, a = ex * hx + ez * hz; if (a > 0 && a < (O.len + T.len) / 2 + 5 && Math.abs(ex * hz - ez * hx) < 2.2) stop = true; } else if (O !== T && O.dir === T.dir) { const g = (O.s - T.s) * T.dir; if (g > 0 && g < (O.len + T.len) / 2 + 5) stop = true; }
    T.v = lerp(T.v, stop ? 0 : T.v0, 1 - Math.exp(-(stop ? 5 : .9) * dt)); if (stop && T.v < .5 && !T.horn && f > 0) { T.horn = 5; if (AU.ctx && S.sfx) ding([392, 330], .02, .1, .35); } T.horn = Math.max(0, (T.horn || 0) - dt) || 0; T.s += T.dir * T.v * dt; if (T.loop) T.s = (T.s + p.len) % p.len; else { if (T.s > p.len - 6) T.s = 6; if (T.s < 6) T.s = p.len - 6; }
    if (Math.abs(f) < T.len / 2 + .35 && sd < T.hw + .35 && pl.y < H(pl.x, pl.z) + 2.5) { const side = (rx * hz - rz * hx) >= 0 ? 1 : -1, k = T.hw + .37 - sd; pl.x += hz * side * k; pl.z -= hx * side * k; }
    const y = H(x, z), y2 = H(x + hx * 2, z + hz * 2), g = T.grp; g.position.set(x, y + .02, z); g.rotation.order = 'YXZ'; g.rotation.y += angDiff(g.rotation.y, Math.atan2(hx, hz)) * (T.init ? 1 - Math.exp(-6 * dt) : 1); T.init = 1; g.rotation.x = -Math.atan2(y2 - y, 2); g.visible = Math.hypot(x - camera.position.x, z - camera.position.z) < 330;
  }
}
function titleCam(t) { const a = t * .03 - .1; v3.set(-6 + Math.sin(a) * 6, 0, 26 + Math.cos(a) * 3); const tall = innerHeight > innerWidth; if (tall) { camera.position.set(51 + Math.sin(a) * 2, H(51, 21) + 5, 21 + Math.cos(a) * 1.5); camera.lookAt(-10, H(0, 14) + 6.6, 14.5 + Math.sin(a) * 3); } else { camera.position.set(39 + Math.sin(a) * 4, H(39, 12) + 4.6, 9 + Math.cos(a) * 2); camera.lookAt(-10, H(0, 14) + 5.6, 15 + Math.sin(a) * 4); } }
const VILLAGE = { HOMES, ROADS, BRIDGE, BURNS, LE, HOMES_E, survey, trees, homes, traffic, roomGap: roadGap };
