# Program to do sum upto given number

def sumuptonum(no):
    sum=0
    while no!=0:
        sum=sum+no
        no=no-1
    return sum

def main():
    num = int(input("\nEnter a number = "))
    print("Summation upto given numer ",num," is = ", sumuptonum(num))

if __name__=="__main__":
    main()
