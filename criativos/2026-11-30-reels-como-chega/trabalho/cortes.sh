#!/usr/bin/env bash
# Monta a base do Reels "Como chega pra você" a partir do vídeo original da Stephanie.
# O original (185 MB, HDR HLG, 4K 60 fps) fica em "Material para criação/" e NÃO é copiado.
# Rodar de dentro de trabalho/:  bash cortes.sh
#
# Cor: o iPhone grava em HLG (BT.2020). Testamos tonemap hable/mobius e conversão de gamut com zscale:
# saíam reflexos ciano na alça azul ou a imagem lavada. O mais natural foi só trocar a matriz
# BT.2020 -> BT.709 mantendo a curva (o HLG já é compatível com tela comum) e um leve ajuste (contraste +8%, brilho -2%, saturação +14%).
#
# Cortes (segundos do original). Pulamos 3,0 a 3,6 s e 26 s em diante (aparece rosto)
# e 14,5 a 16 s (câmera tremida).
set -e
SRC="../../../Material para criação/IMG_7553.MOV"
CRU="../_previa/base-cru.mp4"   # sem borrão (não sincroniza)
OUT="reels/assets/fotos/base.mp4"
COR="scale=1080:1920:in_color_matrix=bt2020:out_color_matrix=bt709:flags=lanczos,eq=contrast=1.08:brightness=-0.02:saturation=1.14,fps=30,format=yuv420p,setsar=1,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"

# início:duração de cada corte
CORTES=("0.0:2.6" "4.6:2.4" "7.5:2.0" "10.9:2.5" "16.4:2.0" "20.4:2.2")
XF=0.3   # fusão curta entre cortes

args=(); fc=""; i=0
for c in "${CORTES[@]}"; do
  s=${c%%:*}; d=${c##*:}
  args+=(-ss "$s" -t "$d" -i "$SRC")
  fc+="[$i:v]$COR,settb=AVTB,setpts=PTS-STARTPTS[v$i];"
  i=$((i+1))
done

# encadeia as fusões
prev="v0"; off=0
durs=(); for c in "${CORTES[@]}"; do durs+=("${c##*:}"); done
acc=${durs[0]}
for ((k=1; k<${#CORTES[@]}; k++)); do
  off=$(python -c "print(round($acc-$XF,3))")
  fc+="[$prev][v$k]xfade=transition=fade:duration=$XF:offset=$off[x$k];"
  prev="x$k"
  acc=$(python -c "print(round($off+${durs[$k]},3))")
done
fc=${fc%;}

ffmpeg -v error -y "${args[@]}" -filter_complex "$fc" -map "[$prev]" -an \
  -c:v libx264 -preset slow -crf 21 -g 30 -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$CRU"

# A ecobag deitada traz o WhatsApp impresso. Regra da marca: telefone não entra nas peças.
# Borrão suave (elipse com borda esfumada) sobre o número, em janelas de tempo da base.
# Formato: início fim x y largura altura (pixels do quadro 1080x1920)
BORROES=(
  "0.0 2.0 850 1130 130 230"
  "2.0 2.6 790 1110 200 250"
  "2.6 6.1 785 1110 185 175"
  "6.1 6.4 790 1110 290 240"
  "6.4 8.6 900 1140 180 200"
)
fc="[0:v]split=$((${#BORROES[@]}+1))[base]"
for ((k=0; k<${#BORROES[@]}; k++)); do fc+="[s$k]"; done; fc+=";"
prev="base"
for ((k=0; k<${#BORROES[@]}; k++)); do
  read a b x y w h <<< "${BORROES[$k]}"
  fc+="[s$k]crop=$w:$h:$x:$y,gblur=sigma=14,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*clip((1-hypot((X-W/2)/(W/2),(Y-H/2)/(H/2)))*3,0,1)'[b$k];"
  fc+="[$prev][b$k]overlay=$x:$y:enable='between(t,$a,$b)'[o$k];"
  prev="o$k"
done
fc=${fc%;}
ffmpeg -v error -y -i "$CRU" -filter_complex "$fc" -map "[$prev]" -an   -c:v libx264 -preset slow -crf 23 -g 30 -pix_fmt yuv420p   -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$OUT"
echo "base: $acc s -> $OUT"
