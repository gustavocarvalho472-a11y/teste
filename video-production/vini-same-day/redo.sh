#!/bin/bash
# redo.sh K… : waits for the main render to finish, then renders the given chunks again
while pgrep -f "xargs -P 4 -n 1 ./chunk.sh" > /dev/null; do sleep 5; done
printf '%s\n' "$@" | xargs -P 4 -n 1 ./chunk.sh > build/redo.log 2>&1; echo finished >> build/redo.log
