l = [5, 6, 7, 2, 16, 9, 18]

for i in range(1, len(l)):
    t = l[i]
    j = i - 1
    while j >= 0 and l[j] > t:
        j -= 1 
    for k in range(i, j + 1, -1):
        l[k] = l[k - 1]
        
    l[j + 1] = t

print(l)