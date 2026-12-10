from glob import*
from bisect import*
f=glob('/input/*.in')[0][7:]
g=map(int,open('/input/'+f).read().split())
o=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(g):
 a=[]
 for _ in[0]*next(g):x=next(g);j=bisect_left(a,x);a[j:j+1]=[x]
 o.write(f'{len(a)}\n')
