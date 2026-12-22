#!/bin/bash
# winall.sh: zoomwin.py's stages again in the simulator against MUGEN's pictures
cd "$(dirname "$0")"
echo "${@:-zw:zoomw zx:zoomw zy:zoomw2 zz:zoomw3 ta:zoomw4 tb:zoomw5 tc:zoomw6 td:zoomw7 te:zoomw8 tf:zoomw9 tg:zoomw10 th:zoomw11 ti:zoomw12}" | tr ' ' '\n' | xargs -P 4 -I{} sh -c 'a={}; STAGE=${a#*:} bash xpsim.sh ${a%:*} 45 >/dev/null 2>&1; python3 shiftcmp.py ${a%:*} > ../xp/${a%:*}.shift; grep -h "ERROR: Add\|SUMMARY" ../xp/${a%:*}/sim.log'
for a in ${@:-zw zx zy zz ta tb tc td te tf tg th ti}; do grep "shift 1" ../xp/${a%:*}.shift | cut -c1-${W:-330}; done
