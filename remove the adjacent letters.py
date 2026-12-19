input_string=input()
t=[]
for i in input_string:
    if(len(t)==0 or i!=t[-1]):
            t.append(i)
    else:
      while(len(t)>0 and i==t[-1]):
        t.pop()
    
print("".join(t))