# Program to accept list of strings and give only those string whose length greater than 5 using filter and lambda

ChkStrLen= lambda str1: len(str1)==5

def FilterX(Task,StrList):
    ResultList=[]
    for s in StrList:
        if(Task(s)):
            ResultList.append(s)
    return ResultList


def main():
    strlist=[]
    cnt = int(input("\nHow many strings you want to enter = "))
    print(f"\nEnter {cnt} string ")
    for i in range(0,cnt):
        strlist.append(input())

    FData = list(FilterX(ChkStrLen,strlist))
    if(len(FData)==0):
        print("\n In given list no string is having length 5")
    else:
        print("\n String having length 5 = ",FData)

if __name__=="__main__":
    main()
