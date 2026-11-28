#!/usr/bin/env bash
# Re-render the game's sound effects with the Lumina SFX skill (npx skills add LuminaBench/lumina-sfx -g).
# Output: tools/sfx/out/mp3/<cue>.mp3 (mono, 96 kbps, loudness-matched to about -18 dBFS RMS).
# The MP3s are embedded as SFX_BANK in pino.html.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); SKILL=${LUMINA_SFX:-$HOME/.claude/skills/lumina-sfx}
OUT=$HERE/out; rm -rf "$OUT"; mkdir -p "$OUT/wav" "$OUT/mp3"
cd "$SKILL"
while read -r name src rest; do
  [[ -z "$name" ]] && continue
  if [[ $src == @* ]]; then a=(--spec "$HERE/specs/${src#@}.json"); else a=("$src" --id "sfx-$(echo "$name" | sed -E 's/([A-Z])/-\L\1/g')"); fi
  f=$(node --experimental-strip-types --disable-warning=ExperimentalWarning scripts/remix.mjs "${a[@]}" $rest --format wav --dest "$OUT/wav" | tail -1 | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const j=JSON.parse(s); if(!j.pass){console.error(j.error);process.exit(1)} console.log(j.file)})')
  mv "$f" "$OUT/wav/$name.wav"
done < "$HERE/cues.txt"
cd "$OUT/wav"
node "$HERE/levels.mjs" . | awk '{print $1, $7, $9}' | sed 's/\.wav//' | while read -r n pk rms; do
  g=$(node -e "console.log(Math.min(-18-($rms), -1-($pk)).toFixed(2))")
  trim=""; case $n in heart) trim="atrim=0.05:0.66,";; alarm) trim="atrim=0.2:2.4,";; esac
  ffmpeg -nostdin -loglevel error -y -i "$n.wav" -af "${trim}volume=${g}dB" -ac 1 -ar 44100 -c:a libmp3lame -b:a 96k "$OUT/mp3/$n.mp3"
done
echo "rendered $(ls "$OUT/mp3" | wc -l) cues into $OUT/mp3"
