import numpy as np
from PIL import Image
from collections import deque
S = 4  # px per unit
im = Image.open('raster.png').convert('L').resize((round(293.25*S), round(328.12*S)), Image.LANCZOS)
a = np.array(im) > 128   # True = blanc
H, W = a.shape
lab = np.zeros((H, W), np.int32); n = 0; info = []
for y in range(H):
    for x in range(W):
        if a[y, x] and not lab[y, x]:
            n += 1; q = deque([(y, x)]); lab[y, x] = n; cnt = 0; x0 = x1 = x; y0 = y1 = y
            while q:
                cy, cx = q.popleft(); cnt += 1
                x0 = min(x0, cx); x1 = max(x1, cx); y0 = min(y0, cy); y1 = max(y1, cy)
                for ny, nx in ((cy+1, cx), (cy-1, cx), (cy, cx+1), (cy, cx-1)):
                    if 0 <= ny < H and 0 <= nx < W and a[ny, nx] and not lab[ny, nx]:
                        lab[ny, nx] = n; q.append((ny, nx))
            info.append((n, cnt, x0/S, y0/S, x1/S, y1/S))
np.save('lab.npy', lab)
for c in info:
    n, cnt, x0, y0, x1, y1 = c
    if x1 > 105 and x0 < 200 and y1 > 178 and y0 < 255 and cnt > 30:
        print(n, cnt, [round(v) for v in (x0, y0, x1, y1)])
