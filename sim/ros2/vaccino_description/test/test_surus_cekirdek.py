import math
from vaccino_description.surus_cekirdek import Arac, ackermann, delta_sinir, senaryo_komutu, SENARYO, P

def test_ackermann_ic_dis():
    l, r = ackermann(math.radians(10)); assert l > r > 0            # sola dönüş: sol (iç) teker daha çok
    l, r = ackermann(math.radians(-10)); assert r < l < 0

def test_tam_kilit_sinirda():
    l, r = ackermann(delta_sinir()); assert abs(l - P["d_ic_max"]) < 1e-6

def test_senaryo_tamamlanir_ve_durur():
    a = Arac(); t = 0.0; T = sum(s[0] for s in SENARYO)
    while t < T:
        a.adim(0.02, *senaryo_komutu(t)); t += 0.02
        assert all(P["strok"][0] - 1e-9 <= z <= P["strok"][1] + 1e-9 for z in a.suspansiyon())
    assert a.v < 0.05 and max(a.teker) > 100
