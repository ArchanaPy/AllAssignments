# To perform arithematic operation of given number

def addition(num1,num2):
    return num1+num2

def subtraction(num1,num2):
    if num1>num2:
        return num1-num2
    else:
        return num2-num1

def multiplication(num1,num2):
    return num1*num2

def division(num1,num2):
    return num1/num2

def main():
    n1 = (int)(input("\nEnter first number = "))
    n2 = (int)(input("\nEnter second number = "))

    print("\n..........Arithematic Operation of ",n1," and ",n2," is..........")
    print("Addition = ",addition(n1,n2))
    print("Subtraction = ",subtraction(n1,n2))
    print("Multiplication = ",multiplication(n1,n2))
    print("Division = ",division(n1,n2))

if __name__=="__main__":
    main()