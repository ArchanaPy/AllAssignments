#Program to accept list number and find minimum number using lambda and reduce function

FindMinNum= lambda no1,no2: no1 if(no1<no2) else(no2)

def ReduceX(Task,NumList):
    MinNum= NumList[0]
    for i in NumList:
        MinNum= Task(MinNum,i)
    return MinNum

def main():
    NumList=[]
    cnt = int(input("\nHow many elements u want to enter = "))
    print(f"\nEnter {cnt} numbers = ")
    for i in range(0,cnt):
        NumList.append(int(input()))
    MinNum= ReduceX(FindMinNum,NumList)
    print(f"\nMinimum number from list = {MinNum}")

if __name__=="__main__":
    main()
