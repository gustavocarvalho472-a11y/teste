#!/bin/bash
# renderall.sh : every chunk, three at a time
seq 0 30 | xargs -P 3 -I{} ./chunk.sh {}
echo ALL
