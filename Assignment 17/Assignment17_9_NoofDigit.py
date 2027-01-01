# Program to find out number of digit in given number

def ChkDigit(Num):
    cnt=0
    while Num>0:
        D = Num%10
        cnt=cnt+1
        Num= int(Num/10)
    return cnt

def main():
    Num= int(input("\nEnter a number = "))
    print(f"Number of digit in number {Num} = {ChkDigit(Num)}")

if __name__=="__main__":
    main()