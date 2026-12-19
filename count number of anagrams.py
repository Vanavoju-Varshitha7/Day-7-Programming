d={}
t=input()
s=input()
i=0
j=0
count=0
while(j<len(s)):
    while(j-i+1<=len(t)):
        if(s[j] in d):
            d[s[j]]=d[s[j]]-1
        j+=1     
    if(sum(d.values())==0):
        count+=1
    if s[i] in d:
        d[s[i]]=d[s[i]]+1
    i+=1
print(count)

