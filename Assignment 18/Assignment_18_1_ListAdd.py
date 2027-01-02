#Program to perform addition of all list elements

def ListSum(NumList):
    Sum=0
    for i in NumList:
        Sum=Sum+i
    return Sum

def main():
    cnt = int(input("\nHow many numbers you want to enter in list ="))
    NumList=[]
    for i in range(cnt):
        NumList.append(int(input()))
    print(f"\nAddition of all list elements = {NumList} = {ListSum(NumList)}")


if __name__=="__main__":
    main()
