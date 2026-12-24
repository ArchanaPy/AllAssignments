# To find factorial of given number 

def factorial(num):
    fact=1
    while num>=1:
        fact=fact*num
        num=num-1
    return fact

def main():
    n=int(input("\nEnter number to find out factorial = "))
    print("\nFactorial of given number = ",n," is ",factorial(n))

if __name__=="__main__":
    main()