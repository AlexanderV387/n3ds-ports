#!/bin/bash
# xpv.sh NAME COLOUR FROM TO: those ticks, whole
python3 -I "$(dirname "$0")/xpcmp.py" $1 -v $2 $3 $4 | grep '|' | grep -v "^ "
