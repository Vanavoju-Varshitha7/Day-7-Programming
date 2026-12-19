i=0
j=0
l=[3,-1,-2,12,-3,0,4,1,-1,2,-3,4]
t=[]
res=[]
k=int(input())
while(i<=len(l)-k):
    while(j-i+1<=k):
        if(l[j]<0):
            t.append(l[j])
        j+=1
    if(len(t)==0):
        res.append(0)
    else:
      res.append(t[0])
      if(t[0]==l[i]):
        t.pop(0)
    i+=1
print(res)


i = 0
j = 0
l = [3, -1, -2, 12, -3, 0, 4, 1, -1, 2, -3, 4]
t = []
res = []
k = int(input())

while i <= len(l) - k:           # Fix 1: Changed (len(l) - k + 1) to (len(l) - k)
    while j - i + 1 <= k:
        if l[j] < 0:
            t.append(l[j])       # Fix 2: Changed l[i] to l[j]
        j += 1
        
    if len(t) > 0:               # Fix 3: Handle windows with no negative numbers
        res.append(t[0])
        if t[0] == l[i]:
            t.pop(0)
    else:
        res.append(0)
        
    i += 1

print(res)
