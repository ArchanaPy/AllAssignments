#Program to find out frequency of given number in list of all elements

def ChkNumFreq(NumList,Num):
    Freq=0
    for i in NumList:
        if Num==i:
            Freq=Freq+1
    return Freq

def main():
    cnt = int(input("\nHow many numbers you want to enter in list = "))
    print(f"\nEnter {cnt} elements = ")
    NumList=[]
    for i in range(cnt):
        NumList.append(int(input()))
    Num=int(input("\nEnter number which is to find in list = "))
    Freq= ChkNumFreq(NumList,Num)
    if(Freq>0):
        print(f"\nFrequency of entered number {Num} from list of all elements = {NumList} = {Freq}")
    else:
        print(f"\nEntered number {Num} is not found in list of all elements = {NumList}")

if __name__=="__main__":
    main()