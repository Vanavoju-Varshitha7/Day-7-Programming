l=[2,1,4,3,2,2,1,2,3,5]
k=int(input())
prod=1
res=[]
for i in range(k):
    prod*=l[i]
res.append(prod)
for i in range(k+1,len(l)):
    prod=prod*l[i]
    prod/=l[i-k]
    res.append(prod)
print(res)