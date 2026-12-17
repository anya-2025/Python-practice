#Write a programe to calculate the sum and average of marks in all five subjects and give them grades according to there scores, if average score is greater than 100 then display invalid Marks. 
a=int(input("Enter your Maths score:"))
b=int(input("Enter your Science score:"))
c=int(input("Enter your English score:"))
d=int(input("Enter your SST score:"))
e=int(input("Enter your Hindi score:"))

I=a+b+c+d+e
J=I/5
print("Total Score:",I)
print("Average Score:",J)

if J>100:
    print("Invalid Marks")
elif J>90 and J>75:
    print("Grade A")
elif J>74 and J>50:
    print("Grade B")

elif J>49 and J>34:
    print("Grade C")
elif J>33:
    print("Grade D")

else:
    print("Failed")





# leap year
year=int(input("Enter year:"))

print(year)

if year%4==0:
    print(year,"is a leap year")
else:
    print(year,"is not a leap year")
