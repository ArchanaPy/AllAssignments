# Program to display maximum of number 

ChkMax= lambda n1,n2: n1 if n1>n2 else n2

'''
def ChkMax(no1,no2):
    if(no1==no2):
        print("Both number ",no1,no2," are equal")
    elif no1>no2:
        print("Number ",no1 , " is greater")
    else:
        print("Number ",no2," is greater")
'''

def main():
    no1 = int(input("Enter first number = "))
    no2 = int(input("Enter second number = "))
    print("Maximum of 2 number = ",ChkMax(no1,no2))

if __name__=="__main__":
    main()