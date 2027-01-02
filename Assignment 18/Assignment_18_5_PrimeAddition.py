# Program to find out addition of all prime number

import MarvellousNum as M

def PrimeNumSum(ListPrime):
    Sum=0
    for i in ListPrime:
        Sum=Sum+i
    return Sum

def main():
    NumList=[]
    ListPrime=[]
    cnt= int(input("\nEnter how many number you want to enter in list = "))
    print(f"\nEnter {cnt} number= ")
    for i in range(cnt):
        NumList.append(int(input()))

    ListPrime= M.ChkPrime(NumList)
    Sum= PrimeNumSum(ListPrime)

    print("\nFrom given list of elements ",NumList," Prime numbers are =",ListPrime)
    print("\nAddition of all prime number is list = ",'+'.join(str(i) for i in ListPrime),"= ",Sum)

if __name__=="__main__":
    main()