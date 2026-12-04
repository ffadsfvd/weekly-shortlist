import json,math,os
from statistics import*
l=math.log
s=lambda y:linear_regression(range(len(y)),y)
for f in os.listdir('/input'):
 q=[*map(dict.values,json.load(open('/input/'+f))['games'])];E=[]
 r=median([l(b/a)for*_,V,F,S,d,w in q if V>24999and d>30and(a:=sum(w[:7]))*(b:=sum(w[7:]))]or[0])
 for i,*_,V,F,S,d,w in q:
  v=w[-d:];h=len(v);A=d<5
  if V<25e3and(A or all(x<1or y<3*x for x,y in zip(v,v[1:]))):
   m=mean(v[-3:]);y=[l(x+1)for x in v];c=l(max(m,1));u=l(1e5-V);t,o=h>2and s(y)or(0,l(m+1))
   E+=[(5.7*(c+u)-7.2*(o+t*(h-1))-.59*l(max(F/max(1,V)*S,1e-4))-(1.4-.51*(c-u)+4.3*r if A else 9.3*s(y[-7:])[0]+15*t+.16*h),len(E),i)]
 json.dump([x[2]for x in sorted(E)[:(r>=-.12)*[2,6,10][(r>=-.01)+(r>.1)]]],open('/output/'+f[:-2]+'out','w'))