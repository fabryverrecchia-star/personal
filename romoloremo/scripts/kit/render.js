const { chromium } = require('playwright');
const fs = require('fs');
const assets = JSON.parse(fs.readFileSync('assets.json'));
const sc = 250 / 293.25;
const base = { blason: [457.93, 328.12 * sc + 18 + 59.24], logotype: [457.93, 59.24], romolo: [457.93, 59.24], remo: [457.93, 59.24], esperluette: [457.93, 59.24], cle: [32.94, 77.9], monogramme: [185.12, 234.47] };
const COLORS = { carminio: '#811200', terracotta: '#BA3200', foresta: '#1A563D', sable: '#EFDBC0', travertin: '#F3F4F0', noir: '#050505' };
const svgOf = (a, vb, fill) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" fill="${fill}"><title>Romolo &amp; Remo — ${a.name.replace(/&/g,'&amp;')}</title>${a.defs ? '<defs>' + a.defs + '</defs>' : ''}${a.body}</svg>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent('<html><body></body></html>');
  fs.mkdirSync('out/kit/svg', { recursive: true }); fs.mkdirSync('out/kit/png', { recursive: true });
  const meta = [];
  for (const a of assets) {
    const [W, H] = base[a.id] || [293.25, 328.12];
    const S = 8; // px par unité
    const bb = await p.evaluate(async ({ svg, W, H, S }) => {
      const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
      await img.decode();
      const c = document.createElement('canvas'); c.width = Math.ceil(W * S); c.height = Math.ceil(H * S);
      const x = c.getContext('2d'); x.drawImage(img, 0, 0, c.width, c.height);
      const d = x.getImageData(0, 0, c.width, c.height).data;
      let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1;
      for (let y = 0; y < c.height; y++) for (let i = 0; i < c.width; i++) if (d[(y * c.width + i) * 4 + 3] > 8) { if (i < x0) x0 = i; if (i > x1) x1 = i; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      return [x0 / S, y0 / S, (x1 + 1) / S, (y1 + 1) / S];
    }, { svg: svgOf(a, `0 0 ${W} ${H}`, '#000'), W, H, S });
    const pad = Math.max(bb[2] - bb[0], bb[3] - bb[1]) * 0.0;
    const vx = +(bb[0] - pad).toFixed(2), vy = +(bb[1] - pad).toFixed(2), vw = +(bb[2] - bb[0] + 2 * pad).toFixed(2), vh = +(bb[3] - bb[1] + 2 * pad).toFixed(2);
    const vb = `${vx} ${vy} ${vw} ${vh}`;
    const long = 3000, pw = Math.round(vw >= vh ? long : long * vw / vh), ph = Math.round(vh >= vw ? long : long * vh / vw);
    for (const [cn, hex] of Object.entries(COLORS)) {
      const svg = svgOf(a, vb, hex);
      fs.writeFileSync(`out/kit/svg/romoloremo-${a.id}-${cn}.svg`, svg);
      const b64 = await p.evaluate(async ({ svg, pw, ph }) => {
        const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await img.decode();
        const c = document.createElement('canvas'); c.width = pw; c.height = ph; c.getContext('2d').drawImage(img, 0, 0, pw, ph);
        return c.toDataURL('image/png').split(',')[1];
      }, { svg, pw, ph });
      fs.writeFileSync(`out/kit/png/romoloremo-${a.id}-${cn}.png`, Buffer.from(b64, 'base64'));
    }
    meta.push({ id: a.id, name: a.name, vb, png: [pw, ph] });
    console.log(a.id, vb, pw + 'x' + ph);
  }
  fs.writeFileSync('meta.json', JSON.stringify(meta));
  await b.close();
})();
