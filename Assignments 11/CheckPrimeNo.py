# Program to check number is prime or not

def ChkPrime(num):
    cnt=0
    for i in range(1,num+1):
        if num%i==0:
            cnt=cnt+1
    return cnt

def main():
    n = int(input("\nEnter number "))
    count= ChkPrime(n)
    if(count==2):
        print("Given number ", n, " is prime")
    else:
        print("Given number ", n, " is not prime")

if __name__=="__main__":
    main()
        
        