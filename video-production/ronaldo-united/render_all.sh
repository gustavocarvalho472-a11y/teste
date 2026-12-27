#!/bin/bash
# render_all.sh N : first N frames, then the rest (so the opening can be shown while the film renders)
E=$(python3 -c "import json;print(round(json.load(open('build/timeline.json'))['END']*25))")
echo "0 $1" > build/todo.txt; bash render_todo.sh build/frames > build/r1.log 2>&1
echo "$1 $E" > build/todo.txt; bash render_todo.sh build/frames > build/r2.log 2>&1
