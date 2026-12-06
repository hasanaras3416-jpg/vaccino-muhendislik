"""Sürücü Stüdyosu için CAD parçaları (koltuk, 5 noktalı kemer, simit ve göbek), ekibin sürücü GLB'siyle aynı çerçevede.
Sürücü GLB çerçevesi: metre, Y yukarı, +Z ileri, +X sol. Araç (mm): X geri, Y yukarı, Z sol.
Dönüşüm (src/surucu_glb_hazirla.py'nin tersi): x = Z, y = Y + 160, z = 1468 − X (mm); dışa aktarıcı mm→m ve Z-yukarı→Y-yukarı
çevirdiği için önce X etrafında +90° döndürülür. Çalıştır: cad run araclar/studyo/studyo_cad.py → export/studyo/koltuk_kemer.glb"""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import build123d as bd
from OCP.gp import gp_Trsf, gp_GTrsf, gp_Mat, gp_XYZ, gp_Pnt, gp_Ax1, gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform, BRepBuilderAPI_GTransform
import arac_tam as AT

def cevir(c):
    # (X, Y, Z) → (Z, Y+160, 1468−X): det = +1 olan dönüşüm (eksen değişimi + öteleme)
    t = gp_Trsf(); t.SetValues(0, 0, 1, 0,   0, 1, 0, 160,   -1, 0, 0, 1468)
    r = gp_Trsf(); r.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), 1.5707963267948966)
    s = bd.Shape.cast(BRepBuilderAPI_Transform(c.wrapped, r.Multiplied(t), True).Shape())
    s.label, s.color = c.label, c.color
    return s

DESEN = r"^(koltuk|kemer_(?!kulagi)|direksiyon_simidi|direksiyon_cabuk_sokme)"
P = [cevir(c) for c in AT._yapraklar(AT.mekanik_parcalar()) if re.match(DESEN, c.label or "")]
print([p.label for p in P])
out = Path(__file__).resolve().parents[2] / "export/studyo"; out.mkdir(parents=True, exist_ok=True)
bd.export_gltf(bd.Compound(children=P, label="vaccino_kokpit"), str(out / "koltuk_kemer.glb"), binary=True, linear_deflection=0.6, angular_deflection=0.25)
print((out / "koltuk_kemer.glb").stat().st_size // 1024, "KB")
