from glob import*
from bisect import*
for f in glob('/input/*.in'):
 d=map(int,open(f).read().split());r=[]
 for _ in range(next(d)):
  s=[]
  for x in [next(d) for _ in range(next(d))]:
   j=bisect_left(s,x);s[j:j+1]=[x]
  r.append(str(len(s)))
 open('/output/'+f[7:-3]+'.out','w').write('\n'.join(r))
