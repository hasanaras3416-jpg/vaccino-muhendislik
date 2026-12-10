"""Köşe maketi dışa aktarımı: tabla başına 3MF (slicer'a doğrudan), parça başına STL, montaj STEP + GLB.
Çalıştır: cad run araclar/kose_maketi_disa.py  (önce cad run src/kose_maketi.py)"""
# /// script
# dependencies = ["cad[build123d]", "scipy", "trimesh", "numpy", "networkx", "lxml"]
# ///
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from cad import model
import kose_maketi as K

OUT = ROOT / "export/kose_maketi"
if __name__ == "__main__":
    for ad in ("on", "arka"):
        d = OUT / ad; (d / "STL").mkdir(parents=True, exist_ok=True)
        model.export(getattr(K, f"kose_maketi_{ad}"), d / f"kose_maketi_{ad}_montaj.step", d / f"kose_maketi_{ad}_montaj.glb")
        for i in (1, 2):
            model.export(getattr(K, f"tabla_{ad}_{i}"), d / f"tabla_{ad}_{i}.3mf", tolerance=0.02)
        import trimesh
        for i in (1, 2):
            sc = trimesh.load(d / f"tabla_{ad}_{i}.3mf", force="scene")
            for node in sc.graph.nodes_geometry:
                T, gname = sc.graph[node]
                m = sc.geometry[gname].copy(); m.apply_transform(T); m.apply_translation(-m.bounds[0])
                ad_ = str(node).split("/")[-1].replace(" ", "_")
                m.export(d / "STL" / f"{ad_}.stl")
                print(d / "STL" / f"{ad_}.stl", m.bounds[1].round(1))
