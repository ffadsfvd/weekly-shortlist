import json,math,os,statistics as S
l=math.log
def s(y):n=len(y);return sum((i-n/2+.5)*v for i,v in enumerate(y))/(n*n*n-n)*12
for f in os.listdir('/input'):
 G=json.load(open('/input/'+f))['games'];D=[];E=[]
 for g in G:
  V=g['visits'];v=g['daily_visits'];d=g['days_since_release'];a=sum(v[:7]);b=sum(v[7:])
  if V<25e3:
   h=min(d,14);v=v[-h:];A=h<5
   if A or all(x<1or y<3*x for x,y in zip(v,v[1:])):
    L=sum(v[-3:])/min(h,3);y=[l(x+1)for x in v];c=l(max(L,1));u=l(1e5-V);t=h>2and s(y)
    e=sum(y)/h+t*(h-1)/2if h>2else l(L+1)
    E+=[(7.2*e-5.7*(c+u)+.59*l(max(g['favorites']/max(1,V)*g['avg_session_min'],1e-4))+(1.4-.51*(c-u)if A else 9.3*s(y[-7:])+15*t+.16*h),A,g['id'])]
  elif d>30and a*b:D+=[l(b/a)]
 r=S.median(D or[0]);E.sort(key=lambda x:-x[0]-4.3*r*x[1])
 json.dump([x[2]for x in E[:[0,2,6,10][(r>=-.12)+(r>=-.01)+(r>.1)]]],open('/output/'+f[:-2]+'out','w'))
