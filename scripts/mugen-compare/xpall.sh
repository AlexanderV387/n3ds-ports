#!/bin/bash
# xpall.sh [NAMES]: every battery again in the simulator against MUGEN's pictures
cd "$(dirname "$0")"; echo ${@:-e1 e2 e3 e4 e5 e6 e7 e8 e9 eA ea eb ec} | tr ' ' '\n' | xargs -P 4 -I{} sh -c 'bash xpsim.sh {} 45 > ../xp/{}.txt 2>&1'
for t in ${@:-e1 e2 e3 e4 e5 e6 e7 e8 e9 eA ea eb ec}; do cat ../xp/$t.txt; done
