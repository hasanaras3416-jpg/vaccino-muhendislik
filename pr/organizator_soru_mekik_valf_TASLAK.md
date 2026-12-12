# TASLAK — GÖNDERİLMEDİ (12 Ara 2026)
Organizatöre fren mekik valfi sorusu (Shell Eco-marathon 2027, Bölüm I Madde 51 ve Bölüm IV otonom sürüş).
Kaptan onaylayınca takım e-postasından, takım numarası ve fren şeması (`elektrik/fren_v1.pdf`) eki ile gönderilir.
Kişisel e-posta adresi kullanılmaz.

---

**Subject:** Technical question – Urban Concept (Battery Electric, ADC) – hydraulic shuttle valve for autonomous braking (Art. 51)

Dear Technical Committee,

We are team OİB VACCİNO (Urban Concept, Battery Electric, Autonomous Driving Challenge). Before we buy parts, we would like your written confirmation that the braking architecture below complies with Article 51 of the 2027 Official Rules, Chapter I.

**Proposed architecture (schematic attached):**

1. The driver's single brake pedal operates a commercial tandem (dual-circuit) master cylinder (MC1) through a rigid mechanical link. No cable, wire or electronic element sits between the pedal and MC1 (Art. 51b).
2. For the autonomous mode, a second commercial tandem master cylinder (MC2) is pushed by an electric linear actuator. That makes two master cylinders in total (Art. 51e).
3. In each hydraulic circuit (front and rear, independent per Art. 51d), a commercial hydraulic **shuttle valve** connects MC1 and MC2 to the calipers. The valve passes whichever pressure is higher. When the driver presses the pedal, MC1 pressure always reaches the calipers, whatever MC2 is doing. The valve has no electrical parts.
4. Discs, calipers and master cylinders are commercial products with manufacturer documentation, disc thickness ≥ 3 mm, no bicycle brakes (Art. 51c). Four discs, one pedal ≥ 2500 mm² (Art. 51a).
5. A pressure sensor and pedal position sensor let the safety driver's input override the autonomous command (Chapter IV).

**Our questions:**

1. Is a commercial hydraulic shuttle valve (not originally sold as an automotive brake part, but rated for the pressure and with DOT 4 compatible seals) acceptable under Art. 51c, or must it be a part sold specifically for brake systems?
2. Do you consider this architecture "brake-by-wire"? In our design the pedal always acts hydraulically and directly on the calipers through MC1, and the electric actuator only adds pressure in parallel.
3. Is a second master cylinder driven by an electric actuator allowed, as long as the total is two master cylinders (Art. 51e)?
4. If the shuttle valve is not acceptable, could you indicate a configuration you would accept for autonomous braking on an Urban Concept vehicle?

We can send datasheets of the selected valve and master cylinders once we have your answer.

Thank you for your help.

Kind regards,
OİB VACCİNO
Team captain
[team number] · [team e-mail]
