#!/bin/bash
set -e
cd "$(dirname "$0")"
n=$1; slug=$2
python3 ep$n.py info
python3 ep$n.py render 0 2 > r${n}_0.log 2>&1 &
python3 ep$n.py render 1 2 > r${n}_1.log 2>&1 &
wait
printf "file 'p${n}_0.mkv'\nfile 'p${n}_1.mkv'\n" > cc$n.txt
python3 audio.py $n v$n.mp3
ffmpeg -v error -y -f concat -safe 0 -i cc$n.txt -i mix$n.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 2550k -maxrate 3400k -bufsize 6000k -vf hqdn3d=1.5:1.5:4:4 -pix_fmt yuv420p -pass 1 -passlogfile pl$n -an -f null /dev/null
ffmpeg -v error -y -f concat -safe 0 -i cc$n.txt -i mix$n.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 2550k -maxrate 3400k -bufsize 6000k -vf hqdn3d=1.5:1.5:4:4 -pix_fmt yuv420p -pass 2 -passlogfile pl$n -c:a aac -b:a 160k -shortest -movflags +faststart out/algaz-$n-$slug.mp4
ls -la out/algaz-$n-$slug.mp4
