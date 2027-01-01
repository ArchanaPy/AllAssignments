# Program to perform addition of factors of given number

def FindNumFactSum(Num):
    Sum=0
    Flist=[]
    for i in range(1,Num):
        if (Num%i==0):
            Sum=Sum+i
            Flist.append(i)
    return Flist,Sum

def main():
    Num = int(input("\nEnter a number = "))
    RList,Sum= FindNumFactSum(Num)    
    print("\nAddition of given number= ",Num," Factors ",'+'.join(str(i) for i in RList),"= ",Sum)
    

if __name__=="__main__":
    main()