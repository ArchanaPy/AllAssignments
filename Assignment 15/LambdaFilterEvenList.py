# Program to find even number from list of elements using lambda and filter

ChkEven = lambda no: no%2==0

def FilterX(Task,Elements):
    EvenList=[]
    for i in Elements:
        if(Task(i)):
            EvenList.append(i)        
    return EvenList
    

def main():
    NumList=[]
    ResultList=[]
    cnt= int(input("\nHow many numbers u want to enter ="))
    print("\nPlease enter a numbers = ")
    for i in range(cnt):
        NumList.append(int(input()))
    ResultList=list(FilterX(ChkEven,NumList))

    print("\nAll even number list = ",ResultList)

if __name__=="__main__":
    main()