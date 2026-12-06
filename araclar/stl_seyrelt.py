"""STL seyreltme: MuJoCo bir mesh'te en fazla 200.000 üçgen kabul eder. python3 araclar/stl_seyrelt.py dosya.stl [hedef=150000]"""
import sys, struct, numpy as np
import fast_simplification as fs
def oku(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[80:84])[0]
    V = np.frombuffer(b[84:84 + n * 50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("x", "<u2")]))["v"].reshape(-1, 3)
    Vu, inv = np.unique(V, axis=0, return_inverse=True); return Vu.astype(np.float64), inv.reshape(-1, 3)
def yaz(p, V, F):
    T = V[F].astype(np.float32); nn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); l = np.linalg.norm(nn, axis=1, keepdims=True); nn /= np.where(l == 0, 1, l)
    rec = np.zeros(len(F), dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("x", "<u2")])); rec["n"] = nn; rec["v"] = T.reshape(-1, 9)
    with open(p, "wb") as f: f.write(b"Vaccino sim mesh".ljust(80, b" ")); f.write(struct.pack("<I", len(F))); f.write(rec.tobytes())
def seyrelt(p, hedef=150000):
    V, F = oku(p)
    if len(F) <= hedef: return len(F), len(F)
    V2, F2 = fs.simplify(V, F, target_reduction=1 - hedef / len(F)); yaz(p, V2, F2); return len(F), len(F2)
if __name__ == "__main__":
    print(sys.argv[1], *seyrelt(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 150000))
