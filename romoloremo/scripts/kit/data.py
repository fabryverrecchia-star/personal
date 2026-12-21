import json, csv, zipfile, os, io
r = json.load(open('../ralresult.json'))
FR = {'Signal red':'Rouge de sécurité','Tomato red':'Rouge tomate','Brown red':'Rouge brun','Vermilion':'Orangé sang','Pure red':'Rouge pur','Red orange':'Orangé rouge','RAL orange':'Orange RAL','Pure orange':'Orangé pur','Claret violet':'Violet bordeaux','Pine green':'Vert pin','Jet black':'Noir foncé','Light ivory':'Ivoire clair','Pearl white':'Blanc perlé','Signal white':'Blanc de sécurité'}
def best(name, key):
    l = r[name].get(key) or []
    return l[0] if l else None
PAL = [
 ('Rosso carminio','Façades, soubassements, menuiseries','#811200','3011'),
 ('Rouge logo','Logotype, signalétique','#CF1F00',None),
 ('Rouge pictogramme','Pictogramme, louve','#C22A0F',None),
 ('Terre cuite','Comptoir, céramique','#BA3200',None),
 ('Carrot','Accents, plafond de la loggia, WC','#E94D1C',None),
 ('Cherry','Remo : soubassements, laques','#750831',None),
 ('Forest Green','Remo : murs et plafond','#1A563D',None),
 ('Pitch Black','Métal, ferronnerie','#050505',None),
 ('Sand Dunes','Murs hauts de Romolo, lettrage','#EFDBC0',None),
 ('Sable gris','Fonds, loggia','#E4DDD2',None),
 ('Blanc travertin','Cuisine, technique','#F3F4F0',None),
 ('Rose poudre','Plafond de Romolo','#FFECD6',None),
]
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def cmyk(h):
    R,G,B=[v/255 for v in rgb(h)];k=1-max(R,G,B)
    if k>=1: return (0,0,0,100)
    return tuple(round(100*v) for v in ((1-R-k)/(1-k),(1-G-k)/(1-k),(1-B-k)/(1-k),k))
pal = []
for n, use, hx, force in PAL:
    key = next(k for k in r if r[k]['hex'].upper()==hx.upper())
    c = best(key,'classic'); d = best(key,'design')
    if force and c:
        c = next((x for x in r[key]['classic'] if x[1]=='RAL '+force), c)
    pal.append(dict(name=n, use=use, hex=hx, rgb=rgb(hx), cmyk=cmyk(hx),
        classic=c and dict(code=c[1], name=FR.get(c[2],c[2]), hex=c[3], de=round(c[0],1)),
        design=d and dict(code=d[1], name=d[2], hex=d[3], de=round(d[0],1))))
for p in pal: print(p['name'], p['classic'] and (p['classic']['code'],p['classic']['de']), p['design'] and (p['design']['code'],p['design']['de']))
SURF = [
 ('Façades','Devanture Romolo (12 rue Dauphine) : bois, tôle, encadrements','Rosso carminio','RAL Design 040 30 40 (bois) · RAL 3011 (métal)','Laque satinée extérieure 30–40 GU'),
 ('Façades','Lettrage et enseigne Romolo','Sand Dunes','RAL 1015','Laque mate ou feuille peinte'),
 ('Façades','Devanture Remo (9 rue de Nevers)','Forest Green','RAL Design 170 30 35 · RAL 6028','Laque satinée extérieure'),
 ('Façades','Ferronneries, appliques, quincaillerie','Pitch Black','RAL 9005','Thermolaquage mat texturé'),
 ('Façades','Toile de store','Rosso carminio','Toile teinte sur HEX #811200 (nuancier fabricant)','Acrylique teint masse'),
 ('Loggia','Murs','Sable gris','RAL Design 090 90 05 · RAL 1013','Mat < 5 GU, lessivable'),
 ('Loggia','Plafond','Carrot','RAL 2017','Mat'),
 ('Salle Romolo','Murs hauts','Sand Dunes','RAL Design 080 90 10 · RAL 1015','Mat velouté, lessivable'),
 ('Salle Romolo','Soubassement 0–110 cm','Rosso carminio','RAL Design 040 30 40','Satiné 30–40 GU'),
 ('Salle Romolo','Plafond','Rose poudre','RAL Design 075 90 10','Mat profond'),
 ('Salle Romolo','Menuiseries intérieures, portes, plinthes','Rosso carminio','RAL Design 040 30 40','Satiné 30–40 GU'),
 ('Salle Romolo','Pierre apparente','—','Conserver, brosser, hydrofuge incolore','Naturel'),
 ('Salle Romolo','Comptoir, faïence','Terre cuite','RAL Design 040 40 67 · RAL 2001 (zellige à teinter)','Émaillé brillant'),
 ('Salle Romolo','Pieds, structures, luminaires','Pitch Black','RAL 9005 (ou laiton brut)','Mat texturé'),
 ('Salle Romolo','Banquettes','Rosso carminio / Cherry','Textile ou cuir teint sur HEX','Velours ou cuir'),
 ('Salle Remo','Murs et plafond','Forest Green','RAL Design 170 30 35 · RAL 6028','Mat < 5 GU'),
 ('Salle Remo','Soubassement, comptoir','Cherry','RAL 4004 · RAL Design 010 30 40','Laque brillante 80+ GU'),
 ('Salle Remo','Menuiseries intérieures','Cherry','RAL 4004','Laque brillante'),
 ('Salle Remo','Métal','Pitch Black','Laiton brut + RAL 9005','Mat'),
 ('Sanitaires','Murs et plafond','Cherry','RAL 4004 · RAL Design 010 30 40','Velours lessivable (pièce humide)'),
 ('Sanitaires','Porte, signalétique','Carrot','RAL 2017','Satiné'),
 ('Signalétique','Pictogramme peint, plaques','Rouge pictogramme','RAL 2002 · RAL Design 040 40 67 sur fond RAL 1015','Mat'),
 ('Technique','Cuisine, réserves, locaux techniques','Blanc travertin','RAL 9003 · RAL Design 110 96 02','Satiné alimentaire lessivable'),
 ('Tous espaces','Radiateurs, grilles, trappes','Couleur du mur','Même RAL que le mur','Laque radiateur, même brillance'),
]
os.makedirs('out/kit', exist_ok=True)
with open('out/kit/romoloremo-couleurs.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Couleur','Usage','HEX','RVB','CMJN (indicatif)','RAL Classic','Nom','ΔE2000','RAL Design','Nom','ΔE2000'])
    for p in pal:
        c=p['classic'] or {};d=p['design'] or {}
        w.writerow([p['name'],p['use'],p['hex'],' '.join(map(str,p['rgb'])),' '.join(map(str,p['cmyk'])),c.get('code',''),c.get('name',''),c.get('de',''),d.get('code',''),d.get('name',''),d.get('de','')])
with open('out/kit/romoloremo-ral-surfaces.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Zone','Surface','Couleur','Référence RAL','Finition']);w.writerows(SURF)
meta=json.load(open('meta.json'))
README='''ROMOLO & REMO — Osteria Dinamica, Paris 6e
Kit de marque · Direction artistique Fabrizio Verrecchia x Abysse Lab Paris

svg/  fichiers vectoriels (1 par élément et par couleur)
png/  fichiers PNG transparents, 3000 px sur le grand côté
romoloremo-couleurs.csv      palette, HEX, RVB, CMJN indicatif, RAL Classic et RAL Design
romoloremo-ral-surfaces.csv  cahier des teintes par surface pour l'architecte

Les références RAL sont les teintes les plus proches calculées (ΔE2000).
À valider sur nuancier physique RAL K7 / RAL Design et sur échantillons in situ,
sous l'éclairage du lieu (2700 K), avant commande.
'''
with zipfile.ZipFile('out/kit/romoloremo-kit-de-marque.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('romoloremo-kit/LISEZMOI.txt',README)
    for d in ('svg','png'):
        for fn in sorted(os.listdir('out/kit/'+d)): z.write(f'out/kit/{d}/{fn}',f'romoloremo-kit/{d}/{fn}')
    for fn in ('romoloremo-couleurs.csv','romoloremo-ral-surfaces.csv'): z.write('out/kit/'+fn,'romoloremo-kit/'+fn)
json.dump(dict(pal=pal,surf=SURF,assets=meta),open('pagedata.json','w'),ensure_ascii=False)
print(os.path.getsize('out/kit/romoloremo-kit-de-marque.zip')//1024,'KB')
