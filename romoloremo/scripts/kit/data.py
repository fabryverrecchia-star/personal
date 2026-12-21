import json, csv
r = json.load(open('../ralresult.json'))
def pick(key, code):
    for k in ('classic','design'):
        for x in r[key].get(k) or []:
            if x[1] == code: return dict(code=x[1], name=x[2], hex=x[3], de=round(x[0],1))
    raise SystemExit(code)
FR = {'Light ivory':'Ivoire clair','Signal white':'Blanc de sécurité','Claret violet':'Violet bordeaux'}
# rôle, nom, clé ralresult, hex, RAL retenu (le plus proche), usage
PAL = [
 ('Principale','Rosso carminio','Rosso carminio','#811200','RAL 040 30 40','Façade Romolo, soubassements, menuiseries, ferronneries'),
 ('Principale','Terracotta','Terre cuite','#BA3200','RAL 040 40 67','Comptoir, céramique, signalétique, pictogramme peint'),
 ('Principale','Sand Dunes','Sand Dunes','#EFDBC0','RAL 1015','Murs hauts, plafonds, lettrage de l’enseigne'),
 ('Principale','Blanc travertin','Blanc travertin','#F3F4F0','RAL 9003','Loggia, cuisine, locaux techniques'),
 ('Secondaire','Verde foresta','Forest Green','#1A563D','RAL 170 30 35','Remo : façade, murs et plafond'),
 ('Appoint','Cherry','Cherry','#750831','RAL 010 30 40','Touches : banquettes, laques du comptoir Remo, sanitaires'),
]
def rgb(h): return [int(h[i:i+2],16) for i in (1,3,5)]
def cmyk(h):
    R,G,B=[v/255 for v in rgb(h)];k=1-max(R,G,B)
    return [round(100*v) for v in ((1-R-k)/(1-k),(1-G-k)/(1-k),(1-B-k)/(1-k),k)]
pal=[]
for role,n,key,hx,code,use in PAL:
    ral=pick(key,code); ral['name']=FR.get(ral['name'],ral['name'])
    ral['kind']='RAL Classic' if len(code.split())==2 else 'RAL Design'
    pal.append(dict(role=role,name=n,hex=hx,rgb=rgb(hx),cmyk=cmyk(hx),ral=ral,use=use))
for p in pal: print(p['role'],p['name'],p['ral']['code'],p['ral']['de'])
# Les 4 RAL du chantier
SURF = [
 ('Rosso carminio', ['Devanture Romolo (12 rue Dauphine), encadrements, store','Soubassement 0–110 cm de la salle Romolo','Menuiseries intérieures, portes, plinthes','Ferronneries, appliques, piètements'],
  'Satiné 30–40 GU (bois, plâtre) · thermolaquage mat texturé (métal)'),
 ('Terracotta', ['Comptoir Romolo, faïence et zellige','Pictogramme peint et plaques de signalétique','Plafond de la loggia'],
  'Émaillé brillant (céramique) · mat (peinture)'),
 ('Sand Dunes', ['Murs hauts et plafond de la salle Romolo','Lettrage et enseigne de la façade','Fonds de signalétique'],
  'Mat velouté lessivable, moins de 5 GU'),
 ('Blanc travertin', ['Murs de la loggia','Cuisine, réserves, locaux techniques','Sanitaires : plafond'],
  'Mat (loggia) · satiné alimentaire lessivable (cuisine)'),
]
EXTRA = [
 ('Verde foresta','Secondaire','Remo (9 rue de Nevers) : devanture, murs et plafond de la salle','Laque satinée (façade) · mat (intérieur)'),
 ('Cherry','Appoint','Banquettes, laques du comptoir et soubassement de Remo, murs des sanitaires','Laque brillante 80+ GU · velours lessivable (sanitaires)'),
]
hx={p['name']:p for p in pal}
with open('out/kit/romoloremo-couleurs.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Rôle','Couleur','Usage','HEX','RVB','CMJN (indicatif)','RAL','Nom RAL','ΔE2000'])
    for p in pal: w.writerow([p['role'],p['name'],p['use'],p['hex'],' '.join(map(str,p['rgb'])),' '.join(map(str,p['cmyk'])),p['ral']['code'],p['ral']['name'],p['ral']['de']])
with open('out/kit/romoloremo-ral-surfaces.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['RAL','Couleur','Rôle','Surfaces','Finition'])
    for n,ss,fi in SURF: w.writerow([hx[n]['ral']['code'],n,'Principale',' / '.join(ss),fi])
    for n,role,ss,fi in EXTRA: w.writerow([hx[n]['ral']['code'],n,role,ss,fi])
json.dump(dict(pal=pal,surf=SURF,extra=EXTRA,assets=json.load(open('meta.json'))),open('pagedata.json','w'),ensure_ascii=False)
