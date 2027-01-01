# Program to check whether given number is prime or not

def ChkPrime(Num):
    cnt = 0
    for i in range(1,(Num+1)):
        if(Num%i==0):
            cnt=cnt+1
    return cnt

def main():
    Num= int(input("\nEnter a number = "))
    if (ChkPrime(Num)==2):
        print(f"\nGiven number {Num} is prine")
    else:
        print(f"\nGiven number {Num} is not prine")

if __name__=="__main__":
    main()