#!/bin/bash
# render_todo.sh OUTDIR : render the ranges of build/todo.txt with 4 browsers
python3 - > build/todo4.txt <<'P'
R=[tuple(map(int,l.split())) for l in open('build/todo.txt')]; n=sum(b-a for a,b in R); L=[[] for _ in range(4)]; k=0; c=0
for a,b in R:
    while a<b:
        s=min(b,a+n//4+1-c); L[k].append((a,s)); c+=s-a; a=s
        if c>n//4 and k<3: k+=1; c=0
for x in L: print(' '.join(f'{a}:{b}' for a,b in x))
P
while read -r line; do (for r in $line; do STAGE=stage_full.html node render_stage.js frames $1 25 ${r%:*} ${r#*:} > /dev/null; done) & done < build/todo4.txt; wait
echo frames $(ls $1 | wc -l)
