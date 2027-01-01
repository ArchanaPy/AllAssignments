# Program to find out sum of digit in given number

def DigitSum(Num):
    Sum=0
    while Num>0:
        D = Num%10
        Sum= Sum+D
        Num= int(Num/10)
    return Sum

def main():
    Num= int(input("\nEnter a number = "))
    print(f"Sum of digit in number {Num} = {DigitSum(Num)}")

if __name__=="__main__":
    main()
