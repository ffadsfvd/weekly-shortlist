from statistics import*
from math import*
from glob import*
from json import*
for b in glob('/input/*'):s=load(open(b))['games'];r=median([log(a/x)for*s,d,b in map(dict.values,s)if 30<d and(x:=sum(b[:7]))*(a:=sum(b[7:]))]or[0]);v=sorted((5.7*(c+f)-7.2*j[1]-.59*log(max(1e-4,g/max(1,e)*s))-(1.3-.51*(c-f)+4.3*r if d<5else linear_regression(x[-7:],y[-7:])[0]*9.3+15*j[0]+.16*k),i)for i,*n,e,g,s,d,b in map(dict.values,s)if 25e3>e and(x:=range(1-(k:=len(v:=b[-d:])),1),c:=log(max(1,a:=mean(v[-3:]))),f:=log(1e5-e),j:=2<k and linear_regression(x,y:=[log(a+1)for a in v])or(0,log(a+1)))and all(d<5or i<1or k<3*i for i,k in zip(v,v[1:])));dump([k for i,k in v[:[0,2+(v[2:]<[(50,)]or v[1][0]<v[0][0]+.6),6,10][(r>.1)+(r>-.1)+(r>=0)]]],open('/out'+b[3:-2]+'out','w'))