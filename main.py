from statistics import*
from math import*
from glob import*
from json import*
for r in glob('/input/*'):s=load(open(r))['games'];_=median([log(a/c)for*s,b,r in map(dict.values,s)if(c:=sum(r[:7]))*(a:=sum(r[7:]))*(b>30)]or[0]);z=sorted(((c+f)*5.7-7.2*d[1]-log(max(1e-4,g/max(1,e)*s))*.59-(1.3-(c-f)*.51+_*4.3 if b<5else linear_regression(x[-7:],y[-7:])[0]*9.3+15*d[0]+.16*m),i)for i,*n,e,g,s,b,r in map(dict.values,s)if 25e3>e and(x:=range(1-(m:=len(z:=r[-b:])),1),c:=log(max(1,a:=mean(z[-3:]))),f:=log(1e5-e),d:=linear_regression(x,y:=[log(a+1)for a in z])if 2<m else(0,log(a+1)))and all(b<5or i<1or i*3>m for i,m in zip(z,z[1:])));dump([m for i,m in z][:[2+([(50,)]>z[2:]or z[0][0]+.6>z[1][0]),6,10][(_>=0)+(_>.1)]*(_>-.1)],open('/out'+r[3:-2]+'out','w'))