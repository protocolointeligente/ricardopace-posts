cd /home/claude/work; mkdir -p cuts
python3 - <<'P' > cuts.txt
exec(open("cuts.py").read())
for i,(c,a,d,t) in enumerate(CUTS): print(i,c,a,d)
P
GR="eq=contrast=1.07:saturation=1.1:gamma=0.97,colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.02:bm=-0.02,vignette=angle=PI/4.5"
while read i c a d; do
  [ -f cuts/raw$i.mp4 ] ||   ffmpeg -nostdin -v error -y -ss $a -t $(python3 -c "print($d+0.3)") -i prox/IMG_$c.mp4 -vf "scale=1080:1920,$GR" -c:v libx264 -preset veryfast -crf 14 -an cuts/raw$i.mp4
  python3 ../../rostos.py cuts/raw$i.mp4 cuts/f$i.mp4 refs.npy >/dev/null && echo cut $i
done < cuts.txt
echo ALL
