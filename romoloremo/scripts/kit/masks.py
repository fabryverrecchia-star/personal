import numpy as np, json
import sys; sys.setrecursionlimit(100000)
from PIL import Image, ImageDraw
S = 4
lab = np.load('lab.npy'); H, W = lab.shape
LEGS = [39, 43, 61, 62, 64, 65, 66, 67, 70, 71, 44, 48, 49, 52]
legs = np.isin(lab, LEGS)
def dilate(m, r):
    out = m.copy(); ys, xs = np.ogrid[-r:r+1, -r:r+1]; disk = xs*xs + ys*ys <= r*r
    for dy in range(-r, r+1):
        for dx in range(-r, r+1):
            if disk[dy+r, dx+r]:
                out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out
legsD = dilate(legs, int(2.2*S))
# courbe du dos de la louve (masquée par les enfants) — en unités du viewBox
T = [(80,184),(108,184),(114,187),(124,184),(140,182.5),(160,182.5),(180,184),(195,185),(201,185)]
def poly_mask(pts):
    im = Image.new('1', (W, H), 0); ImageDraw.Draw(im).polygon([(x*S, y*S) for x, y in pts], fill=1)
    return np.array(im, bool)
kidsCoarse = poly_mask([(80,0),(275,0),(275,100),(201,100)] + T[::-1][:-1] + [(80,184)])
belowT = ~poly_mask([(0,0),(293.25,0),(293.25,185)] + T[::-1] + [(0,184)])
kids = kidsCoarse | legsD
# retire les fragments de fourrure de la louve pris dans la découpe des jambes
from collections import deque
ink = (lab == 0) & kids
cl = np.zeros(ink.shape, np.int32); sizes = [0]; k = 0
for y0, x0 in zip(*np.nonzero(ink)):
    if cl[y0, x0]: continue
    k += 1; q = deque([(y0, x0)]); cl[y0, x0] = k; c = 0
    while q:
        y, x = q.popleft(); c += 1
        for ny, nx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1),(y+1,x+1),(y-1,x-1),(y+1,x-1),(y-1,x+1)):
            if 0 <= ny < H and 0 <= nx < W and ink[ny, nx] and not cl[ny, nx]:
                cl[ny, nx] = k; q.append((ny, nx))
    sizes.append(c)
sizes = np.array(sizes)
big = sizes >= 3000
drop = (~big[cl]) & ink
dropped_below = drop & belowT
print('composantes encre', k, 'gardées', int(big[1:].sum()), 'px retirés', int(dropped_below.sum()))
kids = kids & ~dilate(dropped_below, 2) & ~poly_mask([(190.6,197),(205,197),(205,222),(190.6,222)])
wolfFill = legsD & belowT
wolfClip = ~kidsCoarse
np.save('kids.npy', kids); np.save('wolfclip.npy', wolfClip); np.save('wolffill.npy', wolfFill)
def contours(m):
    m = np.pad(m, 1).astype(np.uint8)
    segs = {}
    h, w = m.shape
    a = m[:-1,:-1]; b = m[:-1,1:]; c = m[1:,1:]; d = m[1:,:-1]
    code = a*8 + b*4 + c*2 + d
    ys, xs = np.nonzero((code > 0) & (code < 15))
    E = {'t': lambda x,y:(x+.5,y), 'r': lambda x,y:(x+1,y+.5), 'b': lambda x,y:(x+.5,y+1), 'l': lambda x,y:(x,y+.5)}
    table = {1:[('l','b')],2:[('b','r')],3:[('l','r')],4:[('r','t')],5:[('l','t'),('r','b')],6:[('b','t')],7:[('l','t')],
             8:[('t','l')],9:[('t','b')],10:[('t','r'),('b','l')],11:[('t','r')],12:[('r','l')],13:[('r','b')],14:[('b','l')]}
    nxt = {}
    for y, x in zip(ys, xs):
        for e1, e2 in table[int(code[y,x])]:
            p, q = E[e1](x,y), E[e2](x,y); nxt[p] = q
    loops = []; seen = set()
    for st in list(nxt):
        if st in seen: continue
        loop = []; p = st
        while p not in seen:
            seen.add(p); loop.append(p); p = nxt.get(p)
            if p is None: break
        if len(loop) > 8: loops.append(loop)
    return loops
def rdp(pts, eps):
    if len(pts) < 3: return pts
    a = np.array(pts); s, e = a[0], a[-1]; d = e - s; n = np.hypot(*d)
    dist = np.abs(d[0]*(a[:,1]-s[1]) - d[1]*(a[:,0]-s[0])) / n if n else np.hypot(*(a - s).T)
    i = int(np.argmax(dist))
    if dist[i] > eps: return rdp(pts[:i+1], eps)[:-1] + rdp(pts[i:], eps)
    return [pts[0], pts[-1]]
def to_path(m, eps=0.6):
    out = []
    for lp in contours(m):
        k = len(lp)//2; simp = rdp(lp[:k+1], eps)[:-1] + rdp(lp[k:] + [lp[0]], eps)[:-1]
        if len(simp) < 3: continue
        out.append('M' + 'L'.join(f'{(x-1)/S:.2f} {(y-1)/S:.2f}' for x, y in simp) + 'Z')
    return ''.join(out)
res = {'kids': to_path(kids), 'wolfclip': to_path(wolfClip), 'wolffill': to_path(wolfFill)}
json.dump(res, open('masks.json', 'w'))
print({k: len(v) for k, v in res.items()})
