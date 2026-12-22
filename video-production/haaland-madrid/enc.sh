#!/bin/bash
ffmpeg -v error -y -framerate 25 -i build/frames/%05d.jpg -i build/final_audio.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/haaland-bench.mp4 && echo done
