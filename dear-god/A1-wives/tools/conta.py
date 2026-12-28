from roteiro import R
import json
def en(s): 
    s=s.replace('*','').replace('||','|').strip(' |'); s=' '.join(s.split()); import re; return re.sub(r'([.?!:]"?) \| ',r'\1 ',s).replace(' | ',' ... ')
L=[en(r[1]) for r in R]; c=[len(x) for x in L]; print(sum(c[15:]))
for m in range(25,75): 
  a,b=sum(c[15:m]),sum(c[m:]); 
  if -(-a//1000)+-(-b//1000)<=6 and m-15<=50: print(m,a,b)
json.dump(L,open('en_lines.json','w'))
