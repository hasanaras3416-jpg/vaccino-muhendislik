"""Vaccino şase v3.1 — Ø30x2 Al 6061-T6 boru kafes (her fiziksel boru ayrı gövde).
Eksenler STEP ile aynı: X boyuna (0 = burun), Y düşey (0 = taban borusu ekseni, zemin y=-135), Z yanal.
Dingiller: ön x=475, arka x=2475 (L=2000); iz ön 1010, arka 1010 (v3.1); 16" teker R=250, merkez y=115.
Renk: gri = 27 Kas STEP'ten kalan, turuncu = v3'te eklenen, mavi = koltuk rayı (koltuk gelince konum teyidi)."""
import json
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model

G = json.loads((Path(__file__).parent.parent / "out" / "v31_graph.json").read_text())
X = np.array(G["nodes"]); MEM = G["members"]; GRP = G["groups"]
RENK = {"mevcut": "#9aa5b1", "D11": "#3b82f6"}

def fiziksel_borular():
    """Düz geçen (kaynaksız) düğümlerden ve X kesişimlerinde bir çifti birleştirerek fiziksel boru zincirleri."""
    adj = {}
    for k, (a, b) in enumerate(MEM):
        adj.setdefault(a, []).append(k); adj.setdefault(b, []).append(k)
    def dirv(k, at):
        a, b = MEM[k]; o = b if a == at else a; v = X[o] - X[at]; return v / np.linalg.norm(v)
    pair = {}
    for nd, ks in adj.items():
        free = list(ks)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                ki, kj = ks[i], ks[j]
                if ki in free and kj in free and GRP[ki] == GRP[kj] and dirv(ki, nd) @ dirv(kj, nd) < -0.9995:
                    pair[(nd, ki)] = kj; pair[(nd, kj)] = ki; free.remove(ki); free.remove(kj)
    seen, chains = set(), []
    for k in range(len(MEM)):
        if k in seen: continue
        chain = [k]; seen.add(k)
        for end in (0, 1):
            cur, nd = k, MEM[k][end]
            while (nd, cur) in pair:
                nxt = pair[(nd, cur)]
                if nxt in seen: break
                seen.add(nxt); chain.append(nxt) if end else chain.insert(0, nxt)
                a, b = MEM[nxt]; nd = b if a == nd else a; cur = nxt
        nodes = [i for c in chain for i in MEM[c]]
        pts = X[nodes]; d = pts.max(0) - pts.min(0)
        # uç düğümler: zincirde bir kez geçenler
        cnt = {}
        for i in nodes: cnt[i] = cnt.get(i, 0) + 1
        ends = [i for i, c in cnt.items() if c == 1]
        chains.append(dict(uyeler=chain, a=int(ends[0]), b=int(ends[1]), grup=GRP[chain[0]]))
    return chains

BORULAR = fiziksel_borular()

def boru(a, b, ro=15.0, t=2.0):
    a, b = bd.Vector(*a), bd.Vector(*b); d = b - a
    pl = bd.Plane(origin=a, z_dir=d.normalized())
    return bd.Solid.make_cylinder(ro, d.length, pl) - bd.Solid.make_cylinder(ro - t, d.length, pl)

@model
def sase_v3():
    parts = []
    for i, p in enumerate(BORULAR, 1):
        s = boru(X[p["a"]], X[p["b"]])
        g = p["grup"].split()[0]
        s.label = f"B{i:03d}_{g}" + ("_Bpaketi" if "B paketi" in p["grup"] else "")
        s.color = "#22c55e" if "B paketi" in p["grup"] else RENK.get(g, "#f08a24")
        parts.append(s)
    return bd.Compound(parts, label="sase_v3")

def teker(x, z):
    t = bd.Solid.make_cylinder(250, 90, bd.Plane(origin=(x, 115, z - 45), z_dir=(0, 0, 1)))
    t.color = "#222222"; return t

@model
def sase_v3_yerlesim():
    fr = sase_v3().shape
    ref = []
    for nm, (x, z) in {"teker_on_sol": (475, 505), "teker_on_sag": (475, -505),
                       "teker_arka_sol": (2475, 505), "teker_arka_sag": (2475, -505)}.items():
        t = teker(x, z); t.label = nm; ref.append(t)
    aku = bd.Box(220, 90, 316, align=bd.Align.MIN).moved(bd.Location((2575, 15, -158))); aku.label = "aku_9x5"; aku.color = "#444444"
    bag = bd.Box(500, 400, 200, align=bd.Align.MIN).moved(bd.Location((2167, 316, -100))); bag.label = "bagaj_500x400x200"; bag.color = "#22c55e88"
    ref += [aku, bag]
    return bd.Compound([fr] + ref, label="sase_v3_yerlesim")

if __name__ == "__main__":
    h = sase_v3(); sase_v3_yerlesim()
    print("fiziksel boru:", len(BORULAR), "hacim (örtüşmeli)", round(h.shape.volume / 1e3, 1), "cm3")
