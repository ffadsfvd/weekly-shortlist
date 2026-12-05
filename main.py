from statistics import*
from math import*
from glob import*
from json import*
for r in glob('/input/*'):s=load(open(r))['games'];d=median([log(a/c)for*s,b,r in map(dict.values,s)if b>30and(c:=sum(r[:7]))*(a:=sum(r[7:]))]or[0]);p=sorted(((c+f)*5.7-7.2*l[1]-log(max(1e-4,g/max(1,e)*s))*.59-(1.3-(c-f)*.51+d*4.3 if b<5else linear_regression(x[-7:],y[-7:])[0]*9.3+15*l[0]+.16*m),i)for i,*n,e,g,s,b,r in map(dict.values,s)if 25e3>e and(x:=range(1-(m:=len(p:=r[-b:])),1),c:=log(max(1,a:=mean(p[-3:]))),f:=log(1e5-e),l:=2<m and linear_regression(x,y:=[log(a+1)for a in p])or(0,log(a+1)))and all(b<5or i<1or i*3>m for i,m in zip(p,p[1:])));dump([m for i,m in p][:[0,2+([(50,)]>p[2:]or p[0][0]+.6>p[1][0]),6,10][(d>.1)+(d>-.1)+(d>=0)]],open('/out'+r[3:-2]+'out','w'))