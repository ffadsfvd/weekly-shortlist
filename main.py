import json,os,statistics as S
from math import log as l
def s(y):n=len(y);m=n/2-.5;return sum((i-m)*v for i,v in enumerate(y))/(n*n*n-n)*12
for f in os.listdir('/input'):
 G=json.load(open('/input/'+f,'rb'))['games'];D=[];E=[]
 for i,g in enumerate(G):
  V=g['visits'];v=g['daily_visits'];d=g['days_since_release'];a=sum(v[:7]);b=sum(v[7:])
  if V>24999:
   if d>30and a*b:D+=[l(b/a)]
   continue
  h=min(d,14);v=v[-h:];A=h<5
  if A or max([y/x for x,y in zip(v,v[1:])if x]+[1])<3:
   L=sum(v[-3:])/len(v[-3:]);y=[l(x+1)for x in v];n=len(y);c=l(max(L,1));u=l(1e5-V);t=s(y)if n>2else 0
   e=sum(y)/n+t*(n-1)/2if n>2else l(L+1);q=l(max(g['favorites']/max(1,V)*g['avg_session_min'],1e-4))
   E+=[(7.2*e-5.7*(c+u)+.59*q+(1.4-.51*(c-u)if A else 9.3*s(y[-7:])+15*t+.16*h),A,i)]
 r=S.median(D or[0]);E.sort(key=lambda x:-x[0]-4.3*r*x[1])
 json.dump([G[x[2]]['id']for x in E[:(r>=-.12)*(10if r>.1else 2if r<-.01else 6)]],open('/output/'+f[:-3]+'.out','w'))
