#!/bin/bash
# pin.sh KEY N URL : fetch a Pinterest page and download its images as assets/pin/KEY_NN.jpg
curl -sL -m 40 -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36" "$3" -o pinsrc/$1.html; python3 pinterest_dl.py pinsrc/$1.html $1 $2
