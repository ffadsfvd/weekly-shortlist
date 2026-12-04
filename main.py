import os
from statistics import*
from math import*
from json import*
for n in os.listdir('/input/'):g=load(open('/input/'+n))['games'];r=median([log(b/a)for*_,d,w in map(dict.values,g)if d>30and(a:=sum(w[:7]))*(b:=sum(w[7:]))]or[0]);e=sorted((5.7*(c+m)-7.2*p[1]-.59*log(max(1e-4,f/max(1,t)*s))-(1.3-.51*(c-m)+4.3*r if d<5else 9.3*linear_regression(x[-7:],y[-7:])[0]+15*p[0]+.16*k),i)for i,*_,t,f,s,d,w in map(dict.values,g)if t<25e3and(x:=range(1-(k:=len(v:=w[-d:])),1),c:=log(max(1,a:=mean(v[-3:]))),m:=log(1e5-t),p:=k>2and linear_regression(x,y:=[log(a+1)for a in v])or(0,log(a+1)))and all(d<5or y<3*x or x<1for x,y in zip(v,v[1:])));dump([i for _,i in e[:[0,2+(e[2:]<[(50,)]or e[1][0]<e[0][0]+.6),6,10][(r>.1)+(r>=0)+(r>-.1)]]],open('/output/'+n[:-2]+'out','w'))