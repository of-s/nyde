set -e
node conteudo.js >/dev/null 2>&1; echo conteudo
node estilos.js >/dev/null 2>&1; echo estilos
node humor.js >/dev/null 2>&1; echo humor
node logos_board.js >/dev/null 2>&1; echo logos
node portfolio.js >/dev/null 2>&1; echo portfolio
node bbstatic.js >/dev/null 2>&1; echo bbstatic
for n in bb3 adesivos board_logos; do HQ=1 node rv/run.js $n >/dev/null && python3 rv/som.py $n && echo vid $n; done
ffmpeg -v error -y -i out/rv/bb3_v.mp4 -i out/rv/bb3.wav -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart out/hq/bb3.mp4
ffmpeg -v error -y -i out/rv/adesivos_v.mp4 -i out/rv/adesivos.wav -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart out/hq/nathalia-matos-reels-revelacao-adesivos.mp4
ffmpeg -v error -y -i out/rv/board_logos_v.mp4 -i out/rv/board_logos.wav -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart out/hq/board_logos.mp4
echo FIM
