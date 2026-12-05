from statistics import*
from math import*
from glob import*
from json import*
for r in glob('/input/*'):s=load(open(r))['games'];_=median([log(a/n)for*s,b,r in map(dict.values,s)if(n:=sum(r[:7]))*(a:=sum(r[7:]))*(b>30)]or[0]);p=sorted(((c+log(1e5-e))*5.7-7.2*d[1]-log(max(1e-4,g/max(1,e)*s))*.59-(1.3-(c-log(1e5-e))*.51+_*4.3 if b<5else linear_regression(range(1-n,1)[-7:],y[-7:])[0]*9.3+15*d[0]+.16*n),i)for i,*m,e,g,s,b,r in map(dict.values,s)if 25e3>e and(n:=len(p:=r[-b:]),c:=log(max(1,a:=mean(p[-3:]))),d:=linear_regression(range(1-n,1),y:=[log(a+1)for a in p])if 2<n else(0,log(a+1)))and all(b<5or i<1or i*3>n for i,n in zip(p,p[1:])));dump([n for i,n in p][:[2+([(50,)]>p[2:]or p[0][0]+.6>p[1][0]),6,10][(_>=0)+(_>.1)]*(_>-.1)],open('/out'+r[3:-2]+'out','w'))