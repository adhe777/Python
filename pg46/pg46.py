import armstrong
start,end = map(int,input("Enter two limits:").split())
print("Armstrong numbers are :")
for i  in range (start,end+1):
    if armstrong.check(i):
     print(i)
