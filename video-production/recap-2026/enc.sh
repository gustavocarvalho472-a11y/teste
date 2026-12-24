#!/bin/bash
# enc.sh : picture once (build/video.mp4), then the final mix is muxed in
ffmpeg -v error -y -framerate 25 -i build/frames3/%05d.jpg -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p build/video.mp4 && \
ffmpeg -v error -y -i build/video.mp4 -i build/final_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/nobody-predicted-2026-EN.mp4 && echo done
