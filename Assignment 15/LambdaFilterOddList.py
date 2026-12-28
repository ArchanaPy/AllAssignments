
Chkodd= lambda no: no%2!=0

def filterx(Task,List):
    result=[]
    for i in List:
        if(Task(i)):
            result.append(i)
    return result


def main():
    cnt= int(input("\nHow many numbers u want to enter = "))
    numlist=[]
    oddnumlist=[]
    print(f"\nEnter {cnt} number = ")
    for i in range(cnt):
        numlist.append(int(input()))
    oddnumlist= list(filterx(Chkodd,numlist))
    print("\nAll odd number list = ",oddnumlist)

if __name__=="__main__":
    main()
        