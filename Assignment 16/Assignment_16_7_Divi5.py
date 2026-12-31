# Program to check whether number is divisible by 5 or not

def ChkDivisible(Num):
    if Num%5==0:
        return True
    else:
        return False

def main():
    Num= int(input("\nEnter a number = "))
    if(ChkDivisible(Num)):
        print(f"\n{Num} is divisible by 5")
    else:
        print(f"\n{Num} is not divisible by 5")

if __name__=="__main__":
    main()