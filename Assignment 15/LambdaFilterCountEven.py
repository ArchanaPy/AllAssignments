# Program to do count of all even number using lambda and filter

CountEven = lambda no1 : no1%2==0

def FilterX(Task,Elements):
    cnt=0
    EvenList=[]
    for i in Elements:
        if(Task(i)):
            cnt=cnt+1
            EvenList.append(i)
    return cnt,EvenList

def main():
    Numlist=[]
    ResultList=[]
    cnt= int(input("\nHow many number u want to enter in a list = "))
    print(f"\nEnter {cnt} number : ")
    for i in range(cnt):
        Numlist.append(int(input()))
    Result,ResultList= FilterX(CountEven,Numlist)
    if(len(ResultList)==0):
        print("\nEven number is not present in list")
    else:
        print(f"\nNo Of even number in list is = {Result} and even list are {ResultList}")

if __name__=="__main__":
    main()