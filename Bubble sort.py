l=[5,14,9,4,2,3,6,4]
k=2
while(True):
    flag=False
    for j in range(0,len(l)-k+1):
        if(l[j]>l[j+1]):
            flag=True
            l[j],l[j+1]=l[j+1],l[j]
    k=k+1
    if(not(flag)):
        break
print(l)       