// ============================================================ which town this is. Everything the rest of the code needs to know about the place is in here
// (a sister town has its own version of this file and no storybook village: see the town-kit package)
const SITE = {
  name: 'Bankies World', tag: 'Clydebank, street by street', town: 'Clydebank', home: 'Duntocher', far: 'Faifley', quizAt: 'Dunti', team: 'the Bankies', pub: 'the Goldenhill', book: 'The Night the Bombs Fell: Clydebank, March 1941.',
  about: 'Bankies World: a 3D open-world game of Clydebank, street by street. Walk, ride a scooter or drive the real streets of Duntocher, Hardgate, Faifley, Parkhall, Kilbowie, the town centre and Dalmuir, by day or, in December, on a snowy Christmas Eve. Visit the pubs, shops, churches and landmarks, pick up cash around the streets and buy a scooter, then a car. Plays with touch, or keyboard and mouse.',
  note: 'Duntocher, Hardgate, Faifley and Clydebank down to the river, by day, or on a snowy Christmas Eve in December. The rest of Clydebank is on its way. It loads as you walk: about 20 MB to start, then more as you go, so Wi-Fi is best. Streets and buildings © OpenStreetMap contributors. Hill heights from EU-DEM (Copernicus). Surfaces, leaves, sky and the furniture indoors come from Poly Haven and ambientCG, free for anyone to use.',
  credit: 'Streets based on <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap data, © OpenStreetMap contributors</a>, squeezed a bit for walking. Heights from Copernicus data and the Scottish Government’s laser survey (Open Government Licence), some via <a href="https://open-meteo.com" target="_blank" rel="noopener">Open-Meteo</a>.', coffee: 'https://monzo.me/paulgerardgallagher/2.00?h=WBWfQu', coffeeKey: 'bankies-coffee',
  toon: true, store: 'duntocher-xmas-1', reports: 'duntocher-reports', owner: 'gallpaul8892', repo: 'bankies-world', twin: 'duntocher-christmas',
  start: { id: 'cross', n: 'Hardgate Cross', at: [640, -46, 1.9] }, top: 'bankies', rows: 40, hills: "north",
  dealer: { at: 'the Peugeot garage', full: 'the Peugeot garage in Hardgate', row: 'Cafe, chemist, baker, chippy. You’ll not go hungry on this row.' },
  big: ['round', 'tree', 'dunti', 'goldenhill', 'stmarys', 'townhall', 'titan', 'centre', 'singer', 'jubilee', 'hospital'], roomNames: {},
  order: ['Duntocher', 'Hardgate', 'Faifley', 'Parkhall', 'Radnor Park', 'Braidfield', 'Kilbowie', 'Clydebank', 'Queens Quay', 'Dalmuir', 'Mountblow', 'Drumry', 'Linnvale', 'Whitecrook', 'Yoker', 'Old Kilpatrick'],
  areas: [['Duntocher', -130, 3], ['Hardgate', 640, 30], ['Parkhall', 60, 430], ['Radnor Park', 330, 790], ['Radnor Park', 590, 700], ['Braidfield', 650, 330], ['Kilbowie', 620, 1150], ['Kilbowie', 250, 1150], ['Dalmuir', -497, 930], ['Dalmuir', -420, 1250], ['Mountblow', -787, 298], ['Old Kilpatrick', -1994, -180], ['Drumry', 1186, 1230], ['Linnvale', 1423, 1641], ['Whitecrook', 1200, 1995], ['Clydebank', 520, 1660], ['Clydebank', 470, 1840], ['Clydebank', 780, 1560], ['Clydebank', 640, 1900], ['Clydebank', 320, 1400], ['Queens Quay', 400, 2080], ['Queens Quay', 520, 2240], ['Dalmuir', -650, 900], ['Dalmuir', -620, 1300], ['Mountblow', -930, 560], ['Mountblow', -1000, 820], ['Yoker', 1600, 2450]],
  spots: { tree: [627.5, -46.6, 1.05], cross: [648, -47.5, 1.3], fields: [-152, -603, -2.3], trinity: [231.5, -95.5, 3.05], bridge: [216, -92.5, 2.6], west: [-106, 38, 3.1], joseph: [1352, -446, .76], kirk: [757, -412, 3.35] },
  say: { tree: 'At Hardgate Cross. Pip’s here, with hot chocolate and tablet at the stalls.', fields: 'Open fields above the village, a long view, and the best sledging in Duntocher.', skate: 'Below Abbeylands Road.', dunti: 'Known to everyone as the Dunti.', tavern: 'The sandstone pub on the corner of Morrison Street.', goldenhill: 'Cream walls and a long black sign.', stone: 'Up in Auchnacraig Park, among the trees.' },
  sayd: { fields: 'Open fields above the village, Highland cows and a long view.', dunti: 'Known to everyone as the Dunti. Quiz night’s on.', tavern: 'The sandstone pub on the corner of Morrison Street. Live music.', golf: 'Mind your head.', skate: 'Two ramps, below Abbeylands Road.' },
  more: [
    { id: 'glenheadt', n: 'The Glenhead Tavern', f: 'Low and white, with the bar on the left and the lounge on the right.', real: [82, -40.5, .5] },
    { id: 'chapel', n: 'Chapel Road', f: 'St Mary’s on one side, the primary school on the other.', real: [-31, -92, 2.8] },
    { id: 'garage', n: 'The Peugeot garage', f: 'The car dealer. Scooters from £1,000, cars from £4,000. Ask for Gordon.', real: [617.1, 18, -1.95] },
    { id: 'shops', n: 'Hardgate shops', f: 'Cafe, chemist, baker and chippy, all in a row.', real: [647.3, -44.6, Math.PI] },
    { id: 'round', n: 'Hardgate Roundabout', f: 'The big tree is lit until the bells.', real: [628, -101, 1.9] },
    { id: 'terminus', n: 'Faifley Terminus', f: 'The top of the bus route, under the hills.', real: [1404, -183, 1.9] },
    { id: 'bryson', n: 'Bryson Street', f: 'Four-storey flats on both sides.', real: [1388.3, -303.6, 1.96] },
    { id: 'edin', n: 'Edinbarnet Primary', f: 'The new school campus, above Faifley Road.', real: [936, -505, .1] },
    { id: 'carleith', n: 'Carleith Primary', f: 'The west end, by Stark Avenue.', real: [-521, -98, 1.7] },
    { id: 'craigielea', n: 'Craigielea Road', f: 'Flats, terraces and a long slide home.', real: [-150, -245, -1.6] }
  ]
};
