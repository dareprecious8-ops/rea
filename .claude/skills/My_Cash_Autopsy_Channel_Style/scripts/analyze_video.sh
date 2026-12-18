#!/usr/bin/env bash
# Usage: analyze_video.sh NAME /path/to/video.mp4   (run inside a working dir; creates data/ and sheets/)
# Per-frame stats for EVERY frame + scene cuts + loudness/silence + contact sheet + technical metadata.
set -e; N=$1; V=$2; mkdir -p data sheets frames
ffprobe -v error -show_entries format=duration,bit_rate:stream=codec_name,profile,codec_type,width,height,r_frame_rate,avg_frame_rate,pix_fmt,color_space,color_primaries,color_transfer,sample_aspect_ratio,display_aspect_ratio,nb_frames,bit_rate,sample_rate,channels -of compact "$V" > data/${N}_probe.txt
ffmpeg -v error -i "$V" -vf "fps=1/20,scale=480:-1,tile=6x5" sheets/${N}_sheet_%02d.png
ffmpeg -v error -i "$V" -vf "scale=480:-1,signalstats,scdet=threshold=8,metadata=print:file=data/${N}_perframe.txt" -an -f null - &
ffmpeg -v info -i "$V" -af "silencedetect=noise=-40dB:d=0.3,ebur128=framelog=quiet" -vn -f null - 2> data/${N}_audio.txt &
wait
python3 "$(dirname "$0")/parse_perframe.py" "$N"
