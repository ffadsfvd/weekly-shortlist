import os,json,math
from statistics import*
l=math.log
for f in os.listdir('/input'):
 q=[*map(dict.values,json.load(open('/input/'+f))['games'])];E=[]
 r=median([l(b/a)for*_,V,F,S,d,w in q if V>24999and d>30and(a:=sum(w[:7]))*(b:=sum(w[7:]))]or[0])
 for i,*_,V,F,S,d,w in q:
  v=w[-d:];h=len(v)
  if V<25e3and(d<5or all(x<1or y<3*x for x,y in zip(v,v[1:]))):
   y=[l(x+1)for x in v];m=mean(v[-3:]);c=l(max(m,1));u=l(1e5-V);t,o=h>2and linear_regression(range(h),y)or(0,l(m+1))
   E+=[(5.7*(c+u)-7.2*(o+t*(h-1))-.59*l(max(F/max(1,V)*S,1e-4))-(1.4-.51*(c-u)+4.3*r if d<5else 9.3*linear_regression(range(len(y[-7:])),y[-7:])[0]+15*t+.16*h),i)]
 E.sort();json.dump([i for _,i in E[:(r>=-.12)*[2+(len(E)>1and E[1][0]<E[0][0]+.6),6,10][(r>=-.01)+(r>.1)]]],open('/output/'+f[:-2]+'out','w'))