from statistics import*
from math import*
from glob import*
from json import*
for n in glob('/input/*'):g=load(open(n))['games'];r=median([log(a/x)for*s,d,w in map(dict.values,g)if 30<d and(x:=sum(w[:7]))*(a:=sum(w[7:]))]or[0]);e=sorted((5.7*(c+m)-7.2*p[1]-.59*log(max(1e-4,f/max(1,t)*s))-(1.3-.51*(c-m)+4.3*r if d<5else linear_regression(x[-7:],y[-7:])[0]*9.3+15*p[0]+.16*k),i)for i,*n,t,f,s,d,w in map(dict.values,g)if 25e3>t and(x:=range(1-(k:=len(v:=w[-d:])),1),c:=log(max(1,a:=mean(v[-3:]))),m:=log(1e5-t),p:=2<k and linear_regression(x,y:=[log(a+1)for a in v])or(0,log(a+1)))and all(d<5or i<1or k<3*i for i,k in zip(v,v[1:])));dump([k for i,k in e[:[0,2+(e[2:]<[(50,)]or e[1][0]<e[0][0]+.6),6,10][(r>.1)+(r>-.1)+(r>=0)]]],open('/out'+n[3:-2]+'out','w'))