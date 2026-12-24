import json,sys
w=json.load(open(sys.argv[1]))['palavras']
k=list(w[0].keys())
s,e,t=[x for x in ('ini','start','inicio') if x in k][0],[x for x in ('fim','end') if x in k][0],[x for x in ('w','palavra','word') if x in k][0]
line=[];t0=None
for x in w:
  if t0 is None:t0=x[s]
  line.append(x[t].strip())
  if x[t].strip()[-1:] in '.?!,' or len(line)>8:
    print(f'{t0:6.2f}-{x[e]:6.2f} '+' '.join(line));line=[];t0=None
if line:print(f'{t0:6.2f}- '+' '.join(line))
