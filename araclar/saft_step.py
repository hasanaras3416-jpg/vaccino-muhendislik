"""Aks mili parçaları STEP (yerel koordinat, z = mil ekseni, z=0 iç uç) — şaft siparişi için. 19 Ara 2026.
Çalıştır: cad run araclar/saft_step.py → export/aks_mili/*.step"""
import sys
from pathlib import Path
import build123d as bd
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import tahrik_parca as TP
OUT = ROOT / "export/aks_mili"; OUT.mkdir(parents=True, exist_ok=True)
for ad, f in (("VAC-TAH-P4_ic_saplama", TP.p4), ("VAC-TAH-P6_kayar_ara_mil", TP.p6), ("VAC-TAH-P7_kayar_kovan", TP.p7), ("VAC-TAH-P8_dis_saplama", TP.p8)):
    s = f(); b = s.bounding_box()
    bd.export_step(s, str(OUT / f"{ad}.step")); print(ad, round(b.size.Z, 1), "mm boy, max Ø", round(max(b.size.X, b.size.Y), 1), round(s.volume * 7.85e-6, 3), "kg")
