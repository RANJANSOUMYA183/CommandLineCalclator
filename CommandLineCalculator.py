#Command Line Calculator
print("=====Command-Line Calculator======")
while(True):
    operations = ['+','-','*','/']
    op = input("Enter your operations: ")
    if(op not in operations):
        print("Invalid Operations... Try Again...")
    else:
        try:
            num1 = int(input("Enter First Number For Operations: "))
            num2 = int(input("Enter Second Number For Operations: "))
            if(op == '+'):
                sum = num1 + num2
                print("The Addition of {} and {} is {}".format(num1,num2,sum))
                break
            elif(op == '-'):
                diff = num1 - num2
                print("The Substraction of {} and {} is {}".format(num1,num2,diff))
                break
            elif(op == '*'):
                prod = num1 * num2
                print("The Multiplication of {} and {} is {}".format(num1,num2,prod))
                break
            else:
                if(num2 == 0):
                    raise ZeroDivisionError
                else:
                    div = num1 / num2
                    print("The Division of {} and {} is {}".format(num1,num2,div))
                    break
        except(ValueError):
            print("Don't Enter Alphabets,Symbols or Alphanumerics  in the place of numbers....  Try Again....")
        except(ZeroDivisionError):
            print("Second Number cannot be Zero... Try Again....")