# Program to find out sum of digit

def SumofDigit(num):
    sum=0
    while num>0:
        sum=sum+ (num%10)
        num= int(num/10)
    return sum

def main():
    no = int(input("\nEnter a number = "))
    if(no==0):
        print("Number ",no, " sum = 0")
    else:
        print("Number ",no, " digit sum= ",SumofDigit(no))

if __name__=="__main__":
    main()
