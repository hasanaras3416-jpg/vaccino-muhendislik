# Vaccino: Google Flow (Veo) için showroom videosu paketi

Amaç: v10 tasarımının gerçek hayatta, bir showroom'da nasıl görüneceğini anlamak.
Referans görseller: `referans/` (v10 Blender render'ları, 1600×900).

İstemler İngilizce yazıldı; Veo İngilizce istemde belirgin şekilde daha tutarlı. Açıklamalar Türkçe.

> Not: Flow'un arayüzü sık değişiyor. Aşağıdaki mod adları (Text to Video, Frames to Video, Ingredients to Video) Aralık 2026'da bildiğim hâlleridir [Beyan]. Ekranda adı farklıysa aynı işlevi seçin.

---

## En iyi sonuç için iki adımlı yol (önerilen)

Video modeli bir render'dan doğrudan "gerçek fotoğraf" üretmekte zorlanır; ilk karede detayları kaydırır. Önce render'ı fotoğrafa çevirip sonra o fotoğrafı hareketlendirmek, tasarıma çok daha sadık kalır.

### Adım 1: Render'ı fotoğrafa çevir (Gemini / Flow görsel üretimi)
Yükle: `referans/01_on_uc_ceyrek.jpg` (arka kare için ayrıca `03_arka_uc_ceyrek.jpg`). İstem:

```
Turn this 3D render into a real photograph. Keep the car EXACTLY the same: same shape, proportions, grille, lights,
wheels, roof sensor and every detail; do not redesign anything. Only change materials, lighting and environment so it
looks like a real prototype photographed in a premium car showroom at night.

Materials: satin dark graphite carbon fiber body with a very subtle visible weave and a thin clear coat, smoked dark
glass, brushed champagne-gold trim, real rubber tires, real aluminum rims.
Environment: modern minimalist showroom, polished dark concrete floor with soft reflections, long linear light strips on
the ceiling, large glass walls with blurred city lights outside, nothing else in the room.
Camera: full-frame DSLR, 35 mm lens, eye level, f/4, photorealistic, natural shadows and reflections, no CGI look.
No text, no watermark, no other cars, no people.
```

Birkaç deneme üretin. Izgaranın, farların, LiDAR'ın ve tekerlerin referansla aynı kaldığı kareyi seçin.

### Adım 2: Fotoğrafı hareketlendir (Flow → Frames to Video, başlangıç karesi = Adım 1 fotoğrafı)
Aşağıdaki çekim istemlerinden birini yapıştırın. Her çekim tek bir 8 saniyelik klip içindir.

---

## Araç tanımı (her istemin başına ekleyin)

Bu blok, modelin aracı "sıradan bir sedan"a çevirmesini önler. Kısaltmayın.

```
VACCINO, a small electric GT city-car prototype built by a student engineering team. Keep the exact design from the
reference: compact and narrow (3.24 m long, 1.22 m wide, 1.21 m tall, single-seat, clearly smaller than a normal sedan),
long low hood, cabin set far back, smooth fastback roof ending in a short ducktail. Satin dark graphite carbon-fiber body,
smoked windows, body-colored A-pillars. Front: wide grille with a thin champagne-gold outline, fine dark mesh and five
thin horizontal gold slats, small round gold emblem; very slim claw-shaped LED headlights with a thin amber strip; small
mesh intakes at the corners. Roof: a black cylindrical LiDAR sensor with a gold ring on a small pedestal; small camera
pods at the base of the A-pillars. Rear: one continuous thin red light bar across the full width, four amber claw-like
light blades on each side, "VACCINO" in spaced champagne-gold capital letters, dark lower bumper with diffuser fins.
16-inch silver rims with five thin curved spokes, tall narrow tires.
```

## Ortak stil sonu (her istemin sonuna ekleyin)

```
Photorealistic live-action footage, shot on a cinema camera, 35 mm anamorphic lens, shallow depth of field, real
reflections and shadows, subtle film grain, smooth stabilized camera, 24 fps. Audio: quiet showroom ambience, soft
electronic hum, no music, no voice.
Avoid: changing the car's design, extra doors, wide low-profile tires, a different grille or lights, real car brand
logos, text overlays, morphing or warping of the car.
```

---

## Çekim istemleri

### 1. Açılış: ışıklar yanıyor (ön üç çeyrek)
```
Night. A dark, empty showroom. The ceiling light strips switch on one row at a time from the back of the room towards
the camera, gradually revealing the car from darkness. Reflections sweep across the carbon body. The slim headlights
fade on with a soft white glow and an amber strip. The camera slowly pushes in from a low front three-quarter angle.
```

### 2. Yavaş tur (önden arkaya)
```
The camera performs one slow, continuous 150-degree orbit around the stationary car at eye level, starting at the front
three-quarter view and ending at the rear three-quarter view. Light strips glide across the curved surfaces; the floor
reflects the car. The LiDAR on the roof slowly rotates.
```

### 3. Yan profil, kayan kamera
```
Clean side profile of the car. The camera tracks slowly sideways along the full length of the car from front to rear at
wheel height, showing the long hood, the cabin set far back and the fastback roof. Linear reflections slide along the
doors. Shallow depth of field, background lights softly blurred.
```

### 4. Arka ışıklar
```
Rear three-quarter view, slightly low. The full-width red light bar fades on, then the amber claw blades on both sides
light up in a sequential sweep from inner to outer, twice, like a hazard signal. The gold VACCINO lettering catches the
light. The camera slowly drifts closer.
```

### 5. Detay planları (makro)
```
A sequence of slow macro close-ups, each about two seconds: the champagne-gold slats and fine mesh of the front grille;
the slim claw headlight turning on with its amber strip; the carbon-fiber weave under a moving highlight; the five-spoke
silver rim and the narrow tire sidewall. Very shallow depth of field, slow camera slides.
```

### 6. Ölçek: insan yanında (aracın gerçek boyunu anlamak için)
```
Wide shot. An adult engineer in a plain dark team jacket walks into frame and stops beside the driver door, then rests a
hand on the roof. The car is small and low: its roof reaches only about the person's chest. Natural, unhurried
movement. Camera static at eye level, front three-quarter view.
```

### 7. Showroom'dan çıkış (isteğe bağlı, dış mekân)
```
The large glass doors of the showroom slide open. The car rolls out silently and slowly onto a wet city street at blue
hour, its headlights and red rear light bar reflecting on the wet asphalt. The camera follows from behind at low height,
then stops while the car drives away.
```

---

## Ipuçları
- **Ingredients to Video** seçeneği referans görsel kabul ediyorsa (en fazla 3), şunları verin: `01_on_uc_ceyrek.jpg`, `02_yan.jpg`, `03_arka_uc_ceyrek.jpg`. Tek görsel kabul eden yerde `00_tek_sayfa_4_aci.jpg` kullanılabilir.
- Arka çekimler (4 ve 7) için başlangıç karesini Adım 1'de `03_arka_uc_ceyrek.jpg`'den üretin; önden üretilmiş kareyle arka açıyı tutturmak zordur.
- Her çekimden 3–4 sürüm üretip en sadık olanı seçin. Klipleri Flow'un sahne düzenleyicisinde birleştirin. Önerilen sıra: 1 → 2 → 3 → 5 → 4 → 6 → 7.
- En sık bozulan detaylar şunlardır: ızgaradaki çıtalar, tekerlek kolları, LiDAR ve VACCINO yazısı. Bunlar bozulduysa o kareyi atın; istemle düzeltmeye çalışmak genellikle tutmaz.
- Daha sinematik ton için stil sonuna `warm tungsten accent light from the left` gibi tek bir ışık notu ekleyin; birden fazla ışık isteği karışıklık yaratır.

## Dürüstlük notu
Bu video yapay zekâ ile üretilmiş bir **görselleştirmedir**, aracın fotoğrafı değildir. Sponsorlara ya da sosyal medyada paylaşırken "yapay zekâ ile üretilmiş tasarım görselleştirmesi" diye belirtin. Yarışma raporlarında gerçek fotoğraf yerine kullanmayın. Görüntülerdeki malzeme, yansıma ve ölçek modelin yorumudur; ölçülü tasarım verisi için `export/vaccino_v10/` geçerlidir.
