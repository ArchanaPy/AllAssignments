# Program to accept list of number and display maximum number in that list using lambda and reduce
# 4 6 3 8
MaxNum= lambda no1,no2 : no1 if(no1>no2) else(no2)

def mapx(Task,Numlist):
    finalmax=0
    for i in Numlist:
        finalmax= MaxNum(finalmax,i)
    return finalmax

def main():
    NumList=[]
    cnt= int(input("\nHow many numbers u want to enter in list = "))
    print("\nEnter a numbers =")
    for i in range(0,cnt):
        NumList.append(int(input()))
    MData = mapx(MaxNum,NumList)
    print("\nMaximum number = ",MData)
    
if __name__=="__main__":
    main()