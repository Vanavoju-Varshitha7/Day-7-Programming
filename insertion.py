l=[5,6,7,2,16,9,18]
for i in range(len(l)):
    j=i-1
    while(j>=0):
        if(l[j]<l[i]):
            j-=1
        else:
            p=j
            q=i
            t=l[q]
            for k in range(q,p,-1):
                l[k]=l[k-1]
            l[j+1]=t
print(l)