# n= int(input("enter no:"))

# for i in range(1,n+1):
#   for j in range(i):
#     print('*', end=' ')
#   print()

n=int(input("enter no:"))

for i in range(1,n+1,1):
  print(' '*(n-i)+'*'*(2*i-1))
  

#   rows = 5

# for i in range(1, rows + 1):
#     print(" " * (rows - i) + "*" * (2*i - 1))
