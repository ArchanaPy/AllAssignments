#Program to find out minimum number from list of all elements

def ChkMin(NumList):
    Min=NumList[0]
    for i in NumList:
        for j in NumList:
            if j<i:
                Min=j
    return Min

def main():
    cnt = int(input("\nHow many numbers you want to enter in list = "))
    print(f"\nEnter {cnt} elements = ")
    NumList=[]
    for i in range(cnt):
        NumList.append(int(input()))
    print(f"\nMinimum number from list of all elements = {NumList} = {ChkMin(NumList)}")


if __name__=="__main__":
    main()