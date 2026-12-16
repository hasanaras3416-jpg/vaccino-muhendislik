#!/usr/bin/env bash
# Vaccino V12 üretim zinciri (16 Ara; v11 zincirinin kopyası, çıktılar _v12 ve export/vaccino_v12). Araç kodu src/arac_v11.py (+ 16 Ara TRi x 290, MC2 −50): mafsal açısı → derleme → GLB → görüntüler → mesh çakışma/boşta → mesh kural → STEP. Adım işaretli; yeniden çalıştırılabilir.
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"
export CAD_ENGINE_MEMORY_MB=14500 CAD_ENGINE_WORKER_RSS_MB=14000 CAD_ENGINE_WORKER_CEILING_MB=14500 CAD_ENGINE_CHECK_RSS_MB=12000 CAD_ENGINE_WORKERS=1
ISARET=${ISARET:-/tmp/claude-0/-home-user/6c1bdcf0-3bde-5697-8c01-44bd22337074/scratchpad/v12_isaret}; LOG=$ISARET/log; mkdir -p "$ISARET" "$LOG"
GLB=$ISARET/v12.glb
command -v cad >/dev/null || uv tool install --force cad
python3 -c "import trimesh, manifold3d, networkx, rtree" 2>/dev/null || pip install -q trimesh manifold3d networkx rtree scipy
cad server start >/dev/null 2>&1 || true
gonder() {
  git add -A "$@" && git -c user.name="Vaccino" -c user.email="noreply@anthropic.com" commit -q -m "V12 zinciri: $ADIM

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01R19YnU9SVx4Mq6NE6YnZjY" || true
  for i in 1 2 3 4; do git pull -q --rebase --autostash origin main && git push -q origin main && break; sleep $((i * 5)); done
}
adim() {
  ADIM=$1; shift
  [ -f "$ISARET/$ADIM" ] && { echo "== $ADIM atlandı (bitmiş)"; return 0; }
  echo "== $ADIM başladı $(date +%T)"
  if "$@" > "$LOG/$ADIM.log" 2>&1; then touch "$ISARET/$ADIM"; echo "== $ADIM bitti $(date +%T)"; else echo "== $ADIM HATA"; tail -8 "$LOG/$ADIM.log"; return 1; fi
}
derle() { cad run src/arac_v11.py; }
kimlik() { grep -oE "^vaccino_v11 [0-9a-f-]+" "$LOG/1_derleme.log" | cut -d' ' -f2; }
glb() { cad run src/arac_v11.py >/dev/null && cad model export "$(kimlik)" "$GLB"; }
goruntu() {
  local G=export/vaccino_v12/goruntu ID; ID=$(kimlik); mkdir -p $G
  cad run src/arac_v11.py >/dev/null || return 1
  for v in 'on34:[-2700,1500,3000]' 'arka34:[6000,1500,3000]' 'yan:[1550,450,6500]' 'on:[-5200,700,0]' 'arka:[8200,700,0]' 'ust:[1550,7000,1]' \
           'ust34:[-1500,4200,2800]' 'detay_on_cam:[150,1350,1300]' 'detay_arka_kanatcik:[4300,1100,2500]' 'detay_on_kanatcik:[-900,700,2200]'; do
    n=${v%%:*}; p=${v#*:}; t='[1550,350,0]'; u='[0,1,0]'
    case $n in ust) u='[-1,0,0]';; detay_on_cam) t='[1150,620,0]';; detay_arka_kanatcik) t='[2750,300,550]';; detay_on_kanatcik) t='[300,250,560]';; esac
    cad model snapshot "$ID" $G/v12_$n.png --preview --camera "{\"position\":$p,\"target\":$t,\"up\":$u}" || return 1
  done
}
adim 0_mafsal_aci python3 araclar/mafsal_aci.py out/mafsal_aci_v12.json; { ADIM="mafsal açısı kontrolü"; gonder out/mafsal_aci_v12.json; }
adim 1_derleme derle || exit 1
echo "model: $(kimlik)"
adim 2_glb glb || exit 1
adim 3_goruntu goruntu && { ADIM="CAD görüntüleri"; gonder export/vaccino_v12/goruntu; }   # bu turda görüntü yok (GORUNTU=1 ile açılır)
adim 4_mesh_kontrol python3 -I araclar/mesh_kontrol.py "$GLB" out/mesh_kontrol_v12.json && { ADIM="tam araç mesh çakışma ve boşta parça kontrolü"; gonder out/mesh_kontrol_v12.json; }
adim 5_mesh_kural python3 -I araclar/mesh_kural.py "$GLB" out/mesh_kural_v12.json && { ADIM="şartname ve üretim kontrolleri"; gonder out/mesh_kural_v12.json; }
adim 4b_brep_dogrulama cad run src/cakisma_dogrula_v12.py && { ADIM="çakışmaların B-rep doğrulaması"; gonder out/cakisma_brep_v12.json; }
adim 5b_parca_hacim python3 -I araclar/parca_hacim.py "$GLB" out/parca_hacim_v12.json
yeniden() { cad server stop >/dev/null 2>&1; sleep 2; cad server start >/dev/null 2>&1; }   # her STEP dosyası temiz bellekle
adim 6a_step_mekanik bash -c "$(declare -f yeniden); yeniden; cad run src/step_v12.py mekanik"
kabuk_kopya() ( mkdir -p export/vaccino_v12 && cd export/vaccino_v12 && unzip -o -q ../vaccino_v11/Vaccino_v11_STEP.zip 'Vaccino_v11_02*.step' && for f in Vaccino_v11_02*.step; do mv "$f" "${f/v11/v12}"; done )   # kabuk ve camlar v11 ile aynı (16 Ara'da değişmedi)
adim 6b_step_kabuk kabuk_kopya
adim 6c_step_zip bash -c "cad run src/step_v12.py zip" && { ADIM="STEP paketi"; gonder export/vaccino_v12; }
echo "== ZİNCİR BİTTİ $(date +%T)"; ls "$ISARET"
