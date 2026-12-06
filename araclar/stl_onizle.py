"""Basit gölgeli STL önizleme (matplotlib). python3 araclar/stl_onizle.py giris.stl cikis.png [elev azim] [renk]"""
import sys, struct, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def oku(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[80:84])[0]
    a = np.frombuffer(b[84:84 + n * 50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("x", "<u2")])); return a["v"].reshape(-1, 3, 3)
def ciz(listeler, cikis, elev=22, azim=-58, size=(9, 5.4)):
    fig = plt.figure(figsize=size, dpi=170); ax = fig.add_subplot(111, projection="3d"); ax.set_proj_type("persp", focal_length=0.35)
    L = np.array([0.4, -0.6, 0.9]); L /= np.linalg.norm(L); hep = []
    for T, renk in listeler:
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); l = np.linalg.norm(n, axis=1, keepdims=True); n = n / np.where(l == 0, 1, l)
        k = np.clip(0.35 + 0.65 * np.abs(n @ L), 0, 1)[:, None]; c = np.array(matplotlib.colors.to_rgb(renk))[None] * k
        ax.add_collection3d(Poly3DCollection(T, facecolors=c, edgecolors="none", linewidths=0)); hep.append(T.reshape(-1, 3))
    P = np.vstack(hep); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; r = (hi - lo).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r * 0.6, c[2] + r * 0.6); ax.set_box_aspect((1, 1, 0.6))
    ax.view_init(elev, azim); ax.axis("off"); fig.patch.set_facecolor("#f4f4f2"); plt.subplots_adjust(0, 0, 1, 1); fig.savefig(cikis, facecolor="#f4f4f2"); plt.close(fig)
if __name__ == "__main__":
    ciz([(oku(sys.argv[1]), sys.argv[5] if len(sys.argv) > 5 else "#8a8f96")], sys.argv[2], *(float(x) for x in sys.argv[3:5]))
