"""Vaccino şase v3 iskeleti: 27 Kas STEP + kurallar/kararlar için değişiklikler.
Her değişiklik kod ve gerekçe ile listelenir. Çıktı: out/v3_graph.json (düğüm, çubuk, grup etiketi)."""
import json, sys, numpy as np
V31 = "--v31" in sys.argv   # v3.1: basamak köşegeni yerine bölme düzlemi çerçevesi (geniş arka iz için)

B = json.load(open("out/frame_graph_clean.json"))
NODES = [np.array(p, float) for p in B["nodes"]]
MEM = [dict(a=a, b=b, grup="mevcut") for a, b in B["members"]]
LOG = []

def find(p, tol=2.0):
    p = np.asarray(p, float)
    for i, q in enumerate(NODES):
        if np.linalg.norm(q - p) < tol: return i
    return None

def node(p):
    p = np.asarray(p, float); k = find(p)
    if k is not None: return k
    for m in MEM:                       # çubuk üstündeyse böl
        A, Bp = NODES[m["a"]], NODES[m["b"]]; d = Bp - A; t = (p - A) @ d / (d @ d)
        if 0 < t < 1 and np.linalg.norm(A + t * d - p) < 1.0:
            NODES.append(p); k = len(NODES) - 1
            MEM.append(dict(a=k, b=m["b"], grup=m["grup"])); m["b"] = k
            return k
    NODES.append(p); return len(NODES) - 1

def add(p, q, grup):
    a, b = node(p), node(q); MEM.append(dict(a=a, b=b, grup=grup))

def sym(p, q, grup):
    add(p, q, grup); add([p[0], p[1], -p[2]], [q[0], q[1], -q[2]], grup)

def remove(p, q):
    a, b = find(p), find(q); assert a is not None and b is not None, (p, q)
    n0 = len(MEM); MEM[:] = [m for m in MEM if {m["a"], m["b"]} != {a, b}]; assert len(MEM) == n0 - 1, (p, q)

def move(p, q):
    k = find(p); assert k is not None, p; NODES[k] = np.asarray(q, float)

# --- D1: arka teker (x=2450, iz 875, ±25 mm) ile çakışan kuyruk köşegenleri kaldırılır
for z in (600, -600):
    s = np.sign(z)
    remove([2150, 400, z], [2800, 300, 250 * s]); remove([2150, 550, z], [2800, 300, 250 * s])
LOG.append("D1 kuyruk köşegenleri (2150,y400/550,z±600)→(2800,y300,z±250) kaldırıldı: arka teker çakışması")

# --- D2: bagaj 500 mm için kuyruk tepe düğümleri x 2600→2680 (Madde 46h)
for z in (250, -250): move([2600, 800, z], [2680, 800, z])
LOG.append("D2 kuyruk tepe düğümleri x=2600→2680: bagaj iç boyu 460→≈530 mm")

# --- D3/D4: süspansiyon çemberleri (karar 19.9, L=2000): ön x=395/525, arka x=2385/2565 (dingil 475/2475)
XF, XR = 475, 2475  # dingiller (L=2000)
for x in (XF - 80, XF + 50):
    sym([x, 0, 250], [x, 246, 250], "D3 ön süsp. çemberi"); add([x, 246, -250], [x, 246, 250], "D3 ön süsp. çemberi")
for x in (XR - 90, XR + 90):
    sym([x, 0, 250], [x, 246, 250], "D4 arka süsp. çemberi"); sym([x, 246, 250], [x, 300, 250], "D4 arka süsp. çemberi")
    add([x, 246, -250], [x, 246, 250], "D4 arka süsp. çemberi")
LOG.append("D3/D4 süspansiyon çemberleri (dikme z=±250 + y=246 enine): salıncak ve coilover bağlantıları")

# --- D5: kuyruk yan yüzü çaprazı (çember arkası, teker/aks dışında)
sym([XR + 90, 0, 250], [2800, 300, 250], "D5 kuyruk yan çaprazı (B paketi)")
LOG.append("D5 kuyruk yan çaprazı (2540,0)→(2800,300), z=±250: kaldırılan köşegenlerin yerine")

# --- D6 (2 Ara 2026, v3.2): y=300 yan eşik + V çapraz KALDIRILDI: kapı açıklığını kapatıyordu.
#     Yerine D16: ayak bölgesi yan paneli çaprazı (838,0,±313)→(960,453,±422), kapının önünde.
#     Karşılaştırma src/kapi_varyant.py: burulma 669→591 N·m/° (3,05×roll), 3g SF 1,16→1,26, −1,6 kg.
sym([838, 0, 313], [960, 453, 422], "D16 ayak yanı çaprazı")
LOG.append("D6 kaldırıldı (kapı açıklığı); D16 ayak bölgesi yan çaprazı (838,0,±313)→(960,453,±422)")

# --- D15 (v3.1): basamak köşegeni (2150,y400,z±600)→(2300,y300,z±250) kaldırılır; kuyruk y=300 rayı
#     x=2150 bölme düzlemine uzatılır, bölme düzleminde dikme + üst ray + çapraz. Arka teker x≥2225'te serbest kalır.
if V31:
    for z in (600, -600):
        remove([2150, 400, z], [2300, 300, 250 * np.sign(z)])
    sym([2150, 300, 250], [2300, 300, 250], "D15 bölme çerçevesi")
    sym([2150, 0, 250], [2150, 300, 250], "D15 bölme çerçevesi")
    sym([2150, 300, 250], [2150, 300, 600], "D15 bölme çerçevesi")
    sym([2150, 0, 600], [2150, 300, 250], "D15 bölme çerçevesi")
    LOG.append("D15 basamak köşegeni kaldırıldı; bölme düzleminde (x=2150) dikme z±250 + y=300 ray + çapraz, kuyruk rayı x=2150'ye uzatıldı")

# --- D7: arka halka taban enine x=2150 (bölme sacı alt kenarı) ; D8 omuz kemeri enine y=550
add([2150, 0, -250], [2150, 0, 250], "D7 bölme taban enine")
add([2150, 550, -600], [2150, 550, 600], "D8 omuz kemeri enine")
LOG.append("D7 x=2150 taban enine (bölme sacı); D8 x=2150 y=550 omuz kemeri borusu (Madde 29)")

# D9 (çatı orta enine) denendi ve çıkarıldı: D13 çatı X varken burulmaya katkısı yok (+7 N·m/°),
#   700 N çatı yükü noktasında kaynak oluşturup SF'yi 1.73→1.35'e düşürüyor. ADC lambası X kesişim düğümüne.
# --- D10: burun taban X çaprazları (ayak bölgesi/pedal tabanı)
for (x1, x2), grp in (((175, XF - 80), "D10a burun ön taban X"), ((XF + 50, 770), "D10b burun arka taban X (B paketi)")):
    c = [(x1 + x2) / 2, 0, 0]   # X kesişimi kaynaklı düğüm
    for p in ([x1, 0, -250], [x2, 0, 250], [x1, 0, 250], [x2, 0, -250]): add(p, c, grp)
LOG.append("D10 burun taban X çaprazları x=175–370 ve 500–770")

# --- D11: koltuk destek rayları (konum koltuk gelince kesinleşir)
for x in (1450, 1850):
    for z1, z2 in ((-600, -240), (-240, 240), (240, 600)):
        add([x, 0, z1], [x, 0, z2], "D11 koltuk rayı (sonradan)")
LOG.append("D11 koltuk enine rayları x=1450/1850 (konum koltuğa göre, X çapraz düğümlerinden geçer)")

# --- D12: burun yan kafesi (z=±250 düzlemi): üst ray + çaprazlar (ön teker z≥460'ta, ayak bölmesi içte)
sym([0, 250, 250], [XF - 80, 246, 250], "D12 burun yan kafesi")
sym([XF - 80, 246, 250], [XF + 50, 246, 250], "D12 burun yan kafesi")
sym([XF + 50, 246, 250], [770, 350, 250], "D12 burun yan kafesi")
sym([175, 0, 250], [XF - 80, 246, 250], "D12 burun yan kafesi")
sym([XF + 50, 246, 250], [770, 0, 250], "D12 burun yan kafesi")
LOG.append("D12 burun yan kafesi z=±250: üst ray (0,250)→(395,246)→(525,246)→(770,350) + 2 çapraz")

# --- D13: çatı X çaprazı (sabit tavan altında, görüşü etkilemez)
# D13: çatı X'i yalnız ön yarıda (ön halka köşeleri → yan ray ortaları). Tam boy X kaskın üstünden geçip
#      Madde 26b 50 mm açıklığını sınırlıyordu (sürücü kask taraması). Kesişim düğümü = ADC lamba yeri.
for p in ([1255, 945, 315], [1702.5, 947.5, -318], [1255, 945, -315], [1702.5, 947.5, 318]):
    add(p, [1478.75, 946.25, 0], "D13 çatı ön yarı X (B paketi)")
LOG.append("D13 çatı ön yarı X çaprazı (x 1255–1702): kask üstü açık kalır (Madde 26b)")

# --- D14: çeki kancası boyuna borusu (Madde 46j): kanca (0,0,0) → burun taban X düğümü
add([0, 0, 0], [(175 + XF - 80) / 2, 0, 0], "D14 çeki kancası borusu")
LOG.append("D14 çeki kancası boyuna borusu x=0→X düğümü: kanca yükü eksenel taşınır")

# temizlik: kullanılmayan düğüm
used = sorted({m["a"] for m in MEM} | {m["b"] for m in MEM})
remap = {o: i for i, o in enumerate(used)}
out = dict(nodes=[NODES[i].round(2).tolist() for i in used],
           members=[[remap[m["a"]], remap[m["b"]]] for m in MEM],
           groups=[m["grup"] for m in MEM], log=LOG,
           battery=dict(min=[2580, 15, -158], max=[2800, 105, 158]))
json.dump(out, open("out/v31_graph.json" if V31 else "out/v3_graph.json", "w"), ensure_ascii=False, indent=1)
N = np.array(out["nodes"]); L = {}
for (a, b), g in zip(out["members"], out["groups"]): L[g] = L.get(g, 0) + np.linalg.norm(N[b] - N[a])
print("düğüm", len(N), "çubuk", len(out["members"]))
for g, v in L.items(): print(f"  {g:32s} {v/1000:6.2f} m")
print("toplam", round(sum(L.values()) / 1000, 2), "m")
