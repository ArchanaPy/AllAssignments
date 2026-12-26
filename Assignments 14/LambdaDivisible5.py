# Program to check number divisible by 5

ChkDivisible = lambda no: no%5==0

def main():
    num= int(input("Enter a number = "))
    if(ChkDivisible(num)):
        print(num ," is divisible by 5")
    else:
        print(num ," is not divisible by 5")

if __name__=="__main__":
    main()