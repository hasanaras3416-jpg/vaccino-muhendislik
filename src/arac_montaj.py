"""Şase v3.1 + süspansiyon montajı (görsel ve çakışma kontrolü için)."""
import build123d as bd
from cad import model
import importlib.util, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import sase_v3, suspansiyon_cad

@model
def arac_sase_suspansiyon():
    return bd.Compound([sase_v3.sase_v3().shape, suspansiyon_cad.suspansiyon().shape], label="arac")

if __name__ == "__main__":
    arac_sase_suspansiyon()
