S=/tmp/claude-0/-home-user/15119ee2-9b0a-5e48-aebe-f7a10115162d/scratchpad; v=$1; shift
python3 -I $S/skill/decupagem-pro/scripts/aparar_inicio.py $S/out10/aline_$v.mp4 $S/out10/aline_$v.srt $S/final10/aline_$v.mp4 $S/final10/aline_$v.srt $S/proj9/decup/$v.mp4 2>&1 | tail -1
cd $S/final10; rm -f f_*.jpg; i=0; in=""
for t in "$@"; do ffmpeg -v error -ss $t -i aline_$v.mp4 -frames:v 1 -vf scale=240:-1 f_$i.jpg; in="$in -i f_$i.jpg"; i=$((i+1)); done
n=$((i/2)); a=""; b=""; for k in $(seq 0 $((n-1))); do a="$a[$k]"; done; for k in $(seq $n $((i-1))); do b="$b[$k]"; done
ffmpeg -v error -y $in -filter_complex "${a}hstack=$n[a];${b}hstack=$((i-n))[b];[a][b]vstack" sheet_$v.jpg
