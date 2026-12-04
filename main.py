import json,os
from math import*
from statistics import*
for n in os.listdir('/input/'):G=json.load(open('/input/'+n))['games'];r=median([log(b/a)for*_,d,w in map(dict.values,G)if d>30and(a:=sum(w[:7]))*(b:=sum(w[7:]))]or[0]);E=sorted((5.7*(c+u)-7.2*q[1]-.59*log(max(F/max(1,V)*S,1e-4))-(1.3-.51*(c-u)+4.3*r if d<5else 9.3*linear_regression(R[-7:],y[-7:])[0]+15*q[0]+.16*h),i)for i,*_,V,F,S,d,w in map(dict.values,G)if V<25e3and(R:=range(1-(h:=len(v:=w[-d:])),1),c:=log(max(m:=mean(v[-3:]),1)),u:=log(1e5-V),q:=h>2and linear_regression(R,y:=[log(x+1)for x in v])or(0,log(m+1)))and all(d<5or x<1or y<3*x for x,y in zip(v,v[1:])));json.dump([i for _,i in E[:[0,2+(E[2:3]<[(50,)]or E[1][0]<E[0][0]+.6),6,10][(r>.1)+(r>=0)+(r>-.1)]]],open('/output/'+n[:-2]+'out','w'))
