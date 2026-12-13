import bisect,os
d=list(map(int,open('/input/lis.in').read().split()))
o=[];i=1
for _ in range(d[0] if d else 0):
 n=d[i];i+=1;t=[]
 for x in d[i:i+n]:
  j=bisect.bisect_left(t,x)
  if j==len(t):t.append(x)
  else:t[j]=x
 i+=n;o.append(str(len(t)))
os.makedirs('/output',exist_ok=True)
open('/output/lis.out','w').write('\n'.join(o))
