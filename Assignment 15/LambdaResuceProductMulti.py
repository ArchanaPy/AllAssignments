# Program to do all elements of list multiplication using lambda and reduce

ListMultiplication = lambda no1,no2 : no1*no2

def ReduceX(Task,Elements):
    Sum=1
    for i in Elements:
        Sum=Sum+Task(Sum,i)
    return Sum

def main():
    Numlist=[]
    cnt= int(input("\nHow many number u want to enter in a list = "))
    print(f"\nEnter {cnt} number : ")
    for i in range(cnt):
        Numlist.append(int(input()))
    print("\n Multiplication of all list elements = ",ReduceX(ListMultiplication,Numlist))

if __name__=="__main__":
    main()