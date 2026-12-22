#!/bin/bash
# contrec.sh OUT MOTIF W H: contcap.sh's fight recorded at 60 fps (cont/OUT.mkv), without the debug text
S=/tmp/claude-0/s/542574617194/scratchpad; D=$S/mugenrun/mugen-1.1b1
cp $D/data/mugen.cfg $S/mugen.cfg.keep; trap 'cp $S/mugen.cfg.keep $D/data/mugen.cfg' EXIT
sed -i "s#^motif = .*#motif = $2#; s/^GameWidth.*/GameWidth = $3/; s/^GameHeight.*/GameHeight = $4/; s/^ *Debug *=.*/Debug = 0/I" $D/data/mugen.cfg
export DISPLAY=:99; pgrep -x Xvfb >/dev/null || { (Xvfb :99 -screen 0 1024x768x24 >/dev/null 2>&1 &); sleep 2; }
ffmpeg -loglevel error -y -f x11grab -framerate 60 -video_size $3x$4 -i :99 -t ${LEN:-60} -c:v ffv1 $S/cont/$1.mkv </dev/null & F=$!
STEP=${STEP:-2} bash $S/tools/contcap.sh $1; kill -INT $F; wait $F; ls -la $S/cont/$1.mkv
