l=[5,7,4,9,6,1,3,2]
for i in range(len(l)-1):
    for j in range(i+1,len(l)):
        if(l[j]<l[i]):
            l[i],l[j]=l[j],l[i]
print(l)