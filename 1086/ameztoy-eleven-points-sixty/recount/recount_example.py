import itertools
P=[(0,0),(0,2),(0,4),(1,0),(1,4),(2,0),(2,2),(2,4),(3,0),(3,4),(4,2)]
c=sum(abs((b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1]))==4 for a,b,d in itertools.combinations(P,3))
print(len(set(P)),c,sum(1 for _ in itertools.combinations(P,3)))
