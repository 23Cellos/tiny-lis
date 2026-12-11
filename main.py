from bisect import bisect_left as b
from os import listdir as l
n=l('/input')[0];a=iter(map(int,open('/input/'+n).read().split()));o=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);i=b(t,x);t[i:i+1]=[x]
 o.append(str(len(t)))
open('/output/'+n[:-2]+'out','w').write('\n'.join(o))
