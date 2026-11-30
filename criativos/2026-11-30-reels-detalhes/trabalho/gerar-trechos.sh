#!/bin/sh
# Gera os 5 trechos em câmera lenta usados no Reels "Cuidado em cada detalhe".
# Rodar da raiz do vault. Lê o vídeo original direto da pasta de material (não copiar: 185 MB).
# HDR (HLG) do iPhone convertido para cor normal com tonemap mobius; 60 fps desacelerado para metade (setpts=2*PTS) e saída a 30 fps.
S="Material para criação/IMG_7553.MOV"
O=criativos/2026-11-30-reels-detalhes/trabalho/reels/assets/fotos
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.3:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
mk() { # nome  início_no_original(s)  recorte  [duração_no_original, padrão 1.25]
  ffmpeg -v error -y -ss "$2" -t "${4:-1.25}" -i "$S" -an \
    -vf "$3,scale=1080:1920:flags=lanczos,$TM,setpts=2*PTS,fps=30" \
    -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart "$O/$1.mp4"
}
# Ecobag: recorte que deixa de fora o telefone impresso na ecobag deitada e um objeto vermelho na borda.
mk a-ecobag     0.2  "crop=1400:2489:260:200" 1.7
mk b-saquinho   7.2  "crop=1620:2880:0:960" 1.0
mk c-tecido     17.0 "crop=2160:3840:0:0" 1.1
mk d-amarracoes 22.3 "crop=2160:3840:0:0"
mk e-etiqueta   20.3 "crop=2160:3840:0:0" 1.5
