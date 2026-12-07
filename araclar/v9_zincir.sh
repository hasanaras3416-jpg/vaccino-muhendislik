#!/usr/bin/env bash
# Vaccino v9 tam üretim zinciri: derleme → kural/kütle kontrolü → hedefli çakışma → görüntüler → STEP.
# Her adım bitince sonucunu commit+push eder ve işaret bırakır; makine yeniden başlarsa tekrar çalıştırın, biten adımlar atlanır.
# Çalıştır: bash araclar/v9_zincir.sh   (işaretleri sıfırlamak için: rm -rf $ISARET)
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"
export CAD_ENGINE_MEMORY_MB=13000 CAD_ENGINE_WORKER_RSS_MB=12000 CAD_ENGINE_WORKER_CEILING_MB=12500 CAD_ENGINE_CHECK_RSS_MB=12000 CAD_ENGINE_CHECK_SECONDS=7200 CAD_ENGINE_WORKERS=1
ISARET=${ISARET:-/tmp/claude-0/s/511783456372/scratchpad/v9_isaret}; LOG=$ISARET/log; mkdir -p "$ISARET" "$LOG"
command -v cad >/dev/null || uv tool install --force cad
cad server start >/dev/null 2>&1 || true
gonder() {
  git add -A "$@" && git -c user.name="Vaccino" -c user.email="noreply@anthropic.com" commit -q -m "v9 zinciri: $ADIM

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01YUoMe3p8KGWE5LXiustuGt" || true
  for i in 1 2 3 4; do git pull -q --rebase origin main && git push -q origin main && break; sleep $((i * 5)); done
}
adim() {  # adim AD KOMUT...
  ADIM=$1; shift
  [ -f "$ISARET/$ADIM" ] && { echo "== $ADIM atlandı (bitmiş)"; return 0; }
  echo "== $ADIM başladı $(date +%T)"
  if "$@" > "$LOG/$ADIM.log" 2>&1; then touch "$ISARET/$ADIM"; echo "== $ADIM bitti $(date +%T)"; else echo "== $ADIM HATA (bkz. $LOG/$ADIM.log)"; tail -5 "$LOG/$ADIM.log"; return 1; fi
}
adim 1_derleme cad run src/arac_v9.py || exit 1
ID=$(grep -oE "^vaccino_v9 [0-9a-f-]+" "$LOG/1_derleme.log" | cut -d' ' -f2); echo "model: $ID"
adim 2_kontrol cad run src/kontrol_v9.py && { ADIM="kural ve kütle kontrolü"; gonder out/kural_kontrol_v9.json out/kabuk_kutle_v9.json; }
goruntuler() {
  local G=export/vaccino_v9/goruntu; mkdir -p $G
  cad run src/arac_v9.py > "$LOG/4_yeniden_derleme.log" 2>&1 || return 1        # işçi kapanmışsa model yeniden yüklensin
  for v in 'on34:[-2700,1500,3000]' 'arka34:[6000,1500,3000]' 'yan:[1550,450,6500]' 'on:[-5200,700,0]' 'arka:[8200,700,0]' 'ust34:[-1500,4200,2800]'; do
    n=${v%%:*}; p=${v#*:}
    cad model snapshot "$ID" $G/v9_$n.png --preview --camera "{\"position\":$p,\"target\":[1550,350,0],\"up\":[0,1,0]}" || return 1
  done
}
adim 4_goruntu goruntuler && { ADIM="CAD görüntüleri"; gonder export/vaccino_v9/goruntu; }
adim 5_step cad run src/step_v9.py && { ADIM="STEP paketi"; gonder export/vaccino_v9; }
adim 6_cakisma cad run src/cakisma_v9.py && { ADIM="hedefli çakışma"; gonder out/cakisma_v9.json; }
cad server start >/dev/null 2>&1 || true
echo "== ZİNCİR BİTTİ $(date +%T)"; ls "$ISARET"
