# Program to check whether given number is positive , negative or zero

ChkNumber = lambda No: "Positive" if(No>0) else("Negative" if(No<0) else("Zero"))

def main():
    Num= int(input("\nEnter a number = "))
    Result = ChkNumber(Num)
    print(f"\nGiven number {Num} is {Result}")

if __name__=="__main__":
    main()