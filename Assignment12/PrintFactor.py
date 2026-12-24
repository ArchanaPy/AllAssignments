# Program to display factors of given number

def FindFactor(num):
    FactorList=list()
    i=1
    while i<=num:
        if num%i==0:
            FactorList.append(i)
        i=i+1
    return FactorList

def main():
    n= int(input("\nEnter a number = "))
    print("Factor List of number ",n," is ",FindFactor(n))

if __name__=="__main__":
    main()
