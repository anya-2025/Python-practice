print("---------Simple CALCULATOR--------")
num1=int(input("Enter your first value: "))
num2=int(input("Enter your second value: "))
op=input("Enter operator(+,-,*,/,%,**): ")

match(op):
    case '+':
        print("Sum of two no = ",num1+num2)
    case '-':
        print("Subtraction of two num= ",num1-num2)
    case '*':
        print("Product of two num= ",num1*num2)
    case '/':
        print("Division of two num= ",num1/num2)
    case '%':
        print("Subtraction of two num= ",num1%num2)
    case '**':
        print("Subtraction of two num= ",num1**num2)
