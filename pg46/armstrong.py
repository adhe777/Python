def check(n):
 sum = 0
 temp = n
 digits = len(str(n))
 while temp > 0:
  r = temp%10
  sum = sum + r ** digits
  temp = temp // 10
 return sum == n
