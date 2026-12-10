import os, bisect
c=os.listdir('/input')[0];a=map(int, open('/input/'+c).read().split());f=open('/output/'+c[:-2]+'out','w')
for c in range(next(a)):
 t= []
 for c in map(next, [a]*next(a)):i= bisect.bisect(t, c-1);t[i:i+1]=c,
 print(len(t), file=f)