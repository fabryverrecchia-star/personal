"""Construit les éléments du kit de marque à partir des tracés du brandbook."""
import re, json, sys, os
A = '/home/user/personal/romoloremo/assets/'
def paths(name):
    s = open(A + name + '.svg').read()
    return {pid: (r, d) for pid, r, d in re.findall(r'<path id="([^"]+)" fill-rule="(\w+)" d="([^"]+)"', s)}
P, L, M, K = paths('pictogram'), paths('logotype'), paths('monogram'), paths('key')
m = json.load(open('masks.json'))
def g(ps, ids=None, tf=''):
    sel = ps if ids is None else {k: ps[k] for k in ids}
    inner = ''.join(f'<path fill-rule="{r}" d="{d}"/>' for r, d in sel.values())
    return f'<g{(" transform=%s" % chr(34) + tf + chr(34)) if tf else ""}>{inner}</g>'
picto = g(P)
ET = 'M85 0H275V97H106V132H85Z'
logo = g(L)
# blason : pictogramme centré au-dessus du logotype (largeur picto 250 sur 458)
sc = 250 / 293.25
blason = g(P, tf=f'translate({(457.93-250)/2:.2f} 0) scale({sc:.5f})') + g(L, tf=f'translate(0 {328.12*sc+18:.2f})')
ASSETS = [
 ('blason', 'Blason — symbole + logotype', '', blason),
 ('logotype', 'Logotype ROMOLO&REMO', '', logo),
 ('romolo', 'Mot ROMOLO', '', g(L, [f'logotype-{i}' for i in range(5, 11)])),
 ('remo', 'Mot REMO', '', g(L, [f'logotype-{i}' for i in range(11, 15)])),
 ('esperluette', 'Esperluette', '', g(L, ['logotype-15', 'logotype-16'])),
 ('pictogramme', 'Pictogramme complet', '', picto),
 ('louve', 'La louve', f'<clipPath id="c"><path clip-rule="evenodd" d="{m["wolfclip"]}"/></clipPath>', f'<g clip-path="url(#c)">{picto}</g><path fill-rule="evenodd" d="{m["wolffill"]}"/>'),
 ('enfants', 'Les enfants & l’étendard', f'<clipPath id="c"><path clip-rule="evenodd" d="{m["kids"]}"/></clipPath>', f'<g clip-path="url(#c)">{picto}</g>'),
 ('etendard', 'L’étendard', f'<clipPath id="c"><path d="{ET}"/></clipPath>', f'<g clip-path="url(#c)">{picto}</g>'),
 ('devise', 'Devise R. ⚷ R.', '', g(P, [f'pictogram-{i}' for i in (10, 11, 12, 14, 15)])),
 ('cle', 'La clé', '', g(K)),
 ('monogramme', 'Monogramme', '', g(M)),
]
json.dump([{'id': a, 'name': n, 'defs': d, 'body': b} for a, n, d, b in ASSETS], open('assets.json', 'w'))
print(len(ASSETS), 'éléments')
