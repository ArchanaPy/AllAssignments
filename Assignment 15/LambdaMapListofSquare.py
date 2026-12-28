# Program to find list of square using lambda - map 

NumSquare = lambda no: no*no

'''
def NumSquare(NumList):
    ResultList=[]
    for i in NumList:
        ResultList.append(NumList*NumList)
    return ResultList
'''

def Mapx(Task,Elements):
    ResultList =list()
    for i in Elements:
        ResultList.append(Task(i))
    return ResultList



def main():
    cnt = int(input("\nHow many number u want to enter = "))
    NumList=list()
    NumSquareList=list()
    print("\nEnter the elements = ")
    for i in range(cnt):
        NumList.append(int(input()))

    print("\nSquare of all list elements = ",end=" ")

    NumSquareList = list(Mapx(NumSquare,NumList))

    print(NumSquareList)


if __name__=="__main__":
    main()