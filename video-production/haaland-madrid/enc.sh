#!/bin/bash
# enc.sh : picture once (build/video3.mp4), then the English mix is muxed in; pt/mux_pt.sh reuses the same picture
ffmpeg -v error -y -framerate 25 -i build/frames3/%05d.jpg -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p build/video3.mp4 && \
ffmpeg -v error -y -i build/video3.mp4 -i build/final_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/haaland-bench-v3.mp4 && echo done
