# Program to find factorial of given number

def NumFactorial(Num):
    Fact=1
    FactList=[]
    for i in range(1,(Num+1)):
        Fact=Fact*i
        FactList.append(i)
    print(FactList)
    return FactList,Fact

def main():
    Num = int(input("\nEnter a number ="))
    FactList,Fact = NumFactorial(Num)
    print("\nFactorial of given number= ",Num,"Factor= ",'*'.join(str(i) for i in FactList),Fact)

if __name__=="__main__":
    main()

