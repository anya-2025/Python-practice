# '''review="good morning"
# print(review.find("good"))

# l=['a','a','v','k','l','e','p','m']
# l.sort(reverse=True)
# print(l)


# text="Learn Python with fun and practice"
# print(text.partition("with"))
# print(text.count("a"))

# def remove_element(n):
#     L=[1,5,6,8,100]
#     if n in L:
#         print(L.remove(n))
#         print("L = ",L)
#     else:
#         print("element not found")
# remove_element(100)
    

# emp = {"Arv": (85000,90000),"Ria": (78000,88000),"Jay": (72000,80000),"Tia":(80000,70000)}
# selected = [ ]
# for name in emp:
#  salary = emp[name]
#  average = (salary[0] + salary[1]) / 2
#  if average > 80000:
#     selected.append(name)
# print(selected)

# #Palindrome

# num=input("Enter your value : ")
# if num==num[::-1]:
#     print("It is Palindrome")
# else:
#     print("Not a palindrome")

# #Armstrong

# num=int(input("Enter value:"))
# sum=0
# temp=num
# while temp>0:
#     digit=temp%10
#     sum+=digit**3
#     temp//=10
# if sum==num:
#     print("Armstrong")
# else:
#     print("Not Armstrong")

# #Fibbonacci
# num=int(input("Enter value:"))
# def fibbo(num):
#     a=0
#     b=1
#     print(a)
#     print(b)
#     for i in range(num):
#         c=a+b
#         print(c)
#         a=b
#         b=c
# fibbo(num)

# n=int(input("ENter value:"))
# for i in range(1,n+1):
#     for j in range(i):
#         print("T",end=" ")
#     print()
        



# n=int(input("enter value:"))
# for i in range(1,n+1):
#   for j in range(i):
#     print("*",end=" ")
#   print()

# for i in range(6,0,-1):
#   for j in range(i):
#     print("*",end=" ")
#   print()



# n=int(input("Enter no:"))
# for i in range(n,0,-1):
#   for j in range(i):
#     print("Trisha",end=" ")
#   print()

# num=int(input("Enter value : "))
# i=num
# while i>0:
#   print("*"*i)
#   i-=1


#   num=int(input("enter no:"))
#   i=num
#   while i>0:
#     print(" * "*i)
#     i-=1

'''n=int(input("enter no:"))
i=1
while i<=n:
  space=1
  while space<=n-i:
    print(" ",end=" ")
    space+=1

  star=1
  while star<=2*(i-1):
    print("*",end=" ")
    star+=1
  print()
  i+=1

for k in range(7,40,6):
  print(k+'-')'''

#print(10-3**2**2+144/12)

my_dict={"Name":"Alicia","age":27,"city":"DELHI"}
print(my_dict.get("Not Specified"))
