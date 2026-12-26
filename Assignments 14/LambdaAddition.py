# Program to display addition of 2 number using lambda expression

Addition = lambda no1,no2 : (no1+no2)

def main():
    num1 = int(input("\nEnter first number = "))
    num2 = int(input("\nEnter second number = "))
    print("Addition of 2 number =", Addition(num1,num2))

if __name__=="__main__":
    main()
    