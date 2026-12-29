# Program to display all number from list which is divisible be 3 and 5 using lambda and filter function


ChkDivisible = lambda no: no%3==0 and no%5==0

def filterX(Task,Elements):
    ResultList=[]
    for i in Elements:
        if(Task(i)):
            ResultList.append(i)
    return ResultList


def main():
    Numlist=[]
    ResultList=[]
    cnt= int(input("\nHow many numbers u want to enter in list = "))
    print(f"\nEnter {cnt} numbers = ")
    for i in range(cnt):
        Numlist.append(int(input()))
    ResultList=list(filterX(ChkDivisible,Numlist))
    if(len(ResultList)==0):
        print("\nIn list no number is there which is divisible by 3 and 5")
    else:
        print("\nList of all number divisible by 3 and 5 = ",ResultList)

if __name__=="__main__":
    main()
    
