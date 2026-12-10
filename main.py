import os
from bisect import*
f=next(x for x in os.listdir('/input')if'.in'==x[-3:])
g=map(int,open('/input/'+f).read().split())
s=''
for _ in[0]*next(g):
 a=[]
 for _ in[0]*next(g):x=next(g);j=bisect_left(a,x);a[j:j+1]=[x]
 s+=str(len(a))+'\n'
open('/output/'+f[:-2]+'out','w').write(s)
