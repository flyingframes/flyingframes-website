/* Dusk skyline, seeded so it draws the same on every load */
let seed = 11; const r = () => (seed = seed * 16807 % 2147483647) / 2147483647;
function row(id, base, minH, maxH, minW, maxW, lit) {
  let x = -20, g = '', l = '';
  while (x < 1620) {
    const w = minW + r() * (maxW - minW), h = minH + r() * (maxH - minH), y = base - h;
    g += `<rect x="${x.toFixed(0)}" y="${y.toFixed(0)}" width="${w.toFixed(0)}" height="${(h + 60).toFixed(0)}"/>`;
    if (r() > .72) g += `<rect x="${(x + w * .42).toFixed(0)}" y="${(y - 18).toFixed(0)}" width="3" height="18"/>`;
    if (lit) for (let k = 0; k < 6; k++) if (r() > .55) l += `<rect x="${(x + 6 + r() * (w - 14)).toFixed(0)}" y="${(y + 10 + r() * (h - 20)).toFixed(0)}" width="3" height="2" opacity="${(.35 + r() * .5).toFixed(2)}"/>`;
    x += w + (r() > .7 ? 6 + r() * 20 : 2);
  }
  document.getElementById(id).innerHTML = g;
  if (l) document.getElementById('lights').innerHTML += l;
}
row('far', 800, 70, 210, 30, 70, false);
row('mid', 835, 50, 170, 40, 90, true);
row('near', 880, 30, 110, 60, 140, true);