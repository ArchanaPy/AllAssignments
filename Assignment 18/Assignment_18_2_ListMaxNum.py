#Program to find out maximum number from list of all elements

def ChkMax(NumList):
    Max=1
    for i in NumList:
        if i>Max:
            Max=i
    return Max

def main():
    cnt = int(input("\nHow many numbers you want to enter in list = "))
    print(f"\nEnter {cnt} elements = ")
    NumList=[]
    for i in range(cnt):
        NumList.append(int(input()))
    print(f"\nMaximum number from list of all elements = {NumList} = {ChkMax(NumList)}")


if __name__=="__main__":
    main()