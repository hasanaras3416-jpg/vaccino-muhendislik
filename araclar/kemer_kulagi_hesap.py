"""A2 kemer kulağı el hesabı (12 Ara 2026, kaptan onayı sonrası). Kulak: 6061-T6 6 mm, üstü R20, delik Ø11, 3 mm takviye levhasıyla
boruya TIG. Kural yükü 29d: 200 N her yönde. Mühendislik yükü: 10 kN kayış çekmesi (motor sporu mertebesi, DEVIR/14 A2) [VARSAYIM].
Malzeme: kaynak etkisi bölgesi (HAZ) değerleri, şase hesabıyla aynı: akma 103 MPa, kopma 165 MPa [Hesap girdisi, AWS D1.2 6061-T6 kaynaklı].
Kulak kayış doğrultusunu içeren düzlemde (src/kemer.py), düzlem dışı eğilme yok sayıldı.
Çalıştır: python3 araclar/kemer_kulagi_hesap.py → out/kemer_kulagi_v11.json"""
import json
from pathlib import Path
t, R, D = 6.0, 20.0, 11.0
W = 2 * R
Fy, Fu = 103.0, 165.0
tau_y, tau_u = 0.6 * Fy, 0.6 * Fu
def kontrol(F):
    a_net, a_kes, a_ezil = (W - D) * t, 2 * (R - D / 2) * t, D * t
    s_net, s_kes, s_ez = F / a_net, F / a_kes, F / a_ezil
    return dict(yuk_N=F,
                net_cekme=dict(MPa=round(s_net, 1), SF_akma=round(Fy / s_net, 2), SF_kopma=round(Fu / s_net, 2)),
                kesme_yirtilma=dict(MPa=round(s_kes, 1), SF_akma=round(tau_y / s_kes, 2), SF_kopma=round(tau_u / s_kes, 2)),
                ezilme=dict(MPa=round(s_ez, 1), SF_akma=round(1.5 * Fy / s_ez, 2), SF_kopma=round(1.5 * Fu / s_ez, 2)))
out = dict(aciklama=__doc__.split("\n")[0], olcu=dict(t=t, R=R, delik=D, W=W), malzeme_MPa=dict(akma=Fy, kopma=Fu),
           kural_29d_200N=kontrol(200.0), muhendislik_10kN=kontrol(10000.0))
m = out["muhendislik_10kN"]
out["ozet"] = dict(en_dusuk_SF_akma_10kN=min(v["SF_akma"] for k, v in m.items() if isinstance(v, dict)),
                   en_dusuk_SF_kopma_10kN=min(v["SF_kopma"] for k, v in m.items() if isinstance(v, dict)),
                   eski_5mm_kulak_SF=0.6, kural_200N_en_dusuk_SF=min(v["SF_akma"] for k, v in out["kural_29d_200N"].items() if isinstance(v, dict)))
Path("out/kemer_kulagi_v11.json").write_text(json.dumps(out, ensure_ascii=False, indent=1)); print(json.dumps(out["ozet"], ensure_ascii=False))
