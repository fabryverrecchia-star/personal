import re, math, json, sys
D = sys.argv[1]
def load_classic(p):
    out = {}
    for code, name, hx in re.findall(r"RAL(\d{4}):\s*\{\s*description:\s*'([^']*)',\s*HEX:\s*'(#[0-9A-Fa-f]{6})'", open(p).read()):
        out["RAL " + code] = (name, hx.upper())
    return out
def load_design(p):
    out = {}
    for code, name, r, g, b in re.findall(r"(H\d{3}L\d{2}C\d{2})\s*:\s*\{\s*description:\s*'([^']*)'.*?rgb:\s*\{\s*r:\s*(\d+)\s*,\s*g:\s*(\d+)\s*,\s*b:\s*(\d+)", open(p).read()):
        h, l, c = code[1:4], code[5:7], code[8:10]
        out[f"RAL {h} {l} {c}"] = (name, "#%02X%02X%02X" % (int(r), int(g), int(b)))
    return out
def lab(hx):
    rgb = [int(hx[i:i+2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    x = (lin[0]*0.4124564 + lin[1]*0.3575761 + lin[2]*0.1804375) / 0.95047
    y = (lin[0]*0.2126729 + lin[1]*0.7151522 + lin[2]*0.0721750)
    z = (lin[0]*0.0193339 + lin[1]*0.1191920 + lin[2]*0.9503041) / 1.08883
    f = lambda t: t ** (1/3) if t > 216/24389 else (24389/27*t + 16) / 116
    fx, fy, fz = f(x), f(y), f(z)
    return (116*fy - 16, 500*(fx - fy), 200*(fy - fz))
def de2000(a, b):
    L1, a1, b1 = a; L2, a2, b2 = b
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2); Cm = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cm**7 / (Cm**7 + 25**7)))
    a1p, a2p = a1*(1+G), a2*(1+G)
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360; h2p = math.degrees(math.atan2(b2, a2p)) % 360
    dLp = L2 - L1; dCp = C2p - C1p
    dh = h2p - h1p
    if C1p*C2p == 0: dh = 0
    elif dh > 180: dh -= 360
    elif dh < -180: dh += 360
    dHp = 2*math.sqrt(C1p*C2p)*math.sin(math.radians(dh/2))
    Lpm = (L1 + L2)/2; Cpm = (C1p + C2p)/2
    if C1p*C2p == 0: hpm = h1p + h2p
    elif abs(h1p - h2p) <= 180: hpm = (h1p + h2p)/2
    else: hpm = (h1p + h2p + 360)/2 if h1p + h2p < 360 else (h1p + h2p - 360)/2
    T = 1 - 0.17*math.cos(math.radians(hpm-30)) + 0.24*math.cos(math.radians(2*hpm)) + 0.32*math.cos(math.radians(3*hpm+6)) - 0.20*math.cos(math.radians(4*hpm-63))
    dth = 30*math.exp(-((hpm-275)/25)**2); Rc = 2*math.sqrt(Cpm**7/(Cpm**7+25**7))
    Sl = 1 + 0.015*(Lpm-50)**2/math.sqrt(20+(Lpm-50)**2); Sc = 1 + 0.045*Cpm; Sh = 1 + 0.015*Cpm*T
    Rt = -math.sin(math.radians(2*dth))*Rc
    return math.sqrt((dLp/Sl)**2 + (dCp/Sc)**2 + (dHp/Sh)**2 + Rt*(dCp/Sc)*(dHp/Sh))
C = {k: v for k, v in load_classic(D + "/classic.js").items() if not ("Pearl" in v[0] or "Luminous" in v[0] or k in ("RAL 1026","RAL 3026","RAL 9006","RAL 9007"))}; S = load_design(D + "/design.js")
print("classic", len(C), "design", len(S), file=sys.stderr)
brand = json.loads(sys.argv[2])
res = {}
for key, hx in brand.items():
    L = lab(hx)
    rank = lambda tbl: sorted(((de2000(L, lab(v[1])), k, v[0], v[1]) for k, v in tbl.items()))[:4]
    res[key] = {"hex": hx, "classic": rank(C), "design": rank(S)}
    print(f"\n{key} {hx}")
    for t in ("classic", "design"):
        for d, k, n, h in res[key][t]: print(f"  {t:7} {k:14} {n:24} {h}  ΔE {d:.1f}")
json.dump(res, open(D + "/../ralresult.json", "w"), indent=1)
