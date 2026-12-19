l=[3,5,1,2,0,0,1,3,4,0]
k=int(input())
res=[]
for i in range(len(l)-k+1):
    sum1=0
    for j in range(i,i+k):
        sum1+=l[j]
    res.append(sum1)
print(res)