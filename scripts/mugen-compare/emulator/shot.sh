# shot.sh SECONDS FRAMES EVERY: the emulator with /home/user/imbabura's build (GAME); DIR its save folder, frames in new shots_DIR_*
cd /tmp/claude-0/s/542574617194/scratchpad/azahar; D=${DIR:-save}; O=$(mktemp -d shots_${D}_XXXX)
timeout $1 ./front core/azahar_libretro.so ${GAME:-/home/user/imbabura/imbabura.3dsx} $PWD/$D $2 $3 $O > f_$D.out 2> f_$D.err; echo "exit $?, $(tail -1 f_$D.out)"
convert $O/$(ls $O | tail -1) x_$D.png
