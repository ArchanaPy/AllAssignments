# Program to accept list of number , do summation of all elements with map usage

def mapx(Numlist):
    sum=0
    for i in Numlist:
        sum=sum+i
    return sum


def main():
    NumList=[]
    cnt= int(input("\nHow many numbers do u want to enter = "))
    print(f"\nEnter {cnt} number =")
    for i in range(cnt):
        NumList.append(int(input()))
    ListSum= mapx(NumList)
    print("\nSummation of all list elements = ",ListSum)

if __name__=="__main__":
    main()
