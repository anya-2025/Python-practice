#Q1
gender=input("Enter your Gender:(m/f)")

match gender:
  case "m":
    print("you are male")
  case "f":
    print("you are female")
  case _:
    print("Others")

# Q2 
side=int(input("Enter sides:"))
match side:
  case 1:
    print('Straight Line')
  case 2:
    print('Angle')
  case 3:
    print('Triangle')
  case 4:
    print("Quadrilateral")
  case 5:
    print("Pentagon")
  case 6:
    print("Hexagon")
  case 7:
    print("heptagon")
  case 8:
    print("Octagon")
  case 9:
    print("Nanogon")
  case 10:
    print("Decagon")
  case _:
    print("Polygon")

# Q3 Grade System

marks=int(input("Enter your score:"))

match marks:
  case marks if marks> 90:
    print("A+")
  case marks if marks> 80:
    print("A")
  case marks if marks> 70:
    print("B")
  case marks if marks> 60:
    print("C")
  case marks if marks> 50:
    print("D")
  case marks if marks> 35:
    print("E")
  case _:
    print("Fail")

#Q4 Bus ticket
passenger=input("Enter Value:")

match passenger:
  case 'child':
    print("Pay 10 rupees")
  case 'senior citizen':
    print("Pay 15 rupees")
  case 'Adult':
    print("Pay 25 rupees")
  case 'student':
    print("Pay 20 rupees")
  case _:
    print("No ticket needed")


#Q5 Temparature

tem=float(input("Enter temparature:"))

match tem:
  case tem if tem>35:
    print("Very Hot")
  case tem if tem>20:
    print("Normal Temparature")
  case tem if tem>5:
    print("Cold")
  case tem if tem<4:
    print("Freezing")
  case _:
    print("Invalid temparature")

#Q6 Weather condition with message

season=input("Enter Season:")

match season:
  case "rainy":
    print("It's raining outside. Please bring your Umbrella!")
  case "summer":
    print("Bring your water bottle and stya hydrated!")
  case "winter":
    print("Wear warm clothes")
  case _:
    print("Have a nice day!")
