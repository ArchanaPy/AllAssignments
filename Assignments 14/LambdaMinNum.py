# Program to display minimum of 2 number 

ChkMin= lambda n1,n2: n1 if n1<n2 else n2

'''
def ChkMin(no1,no2):
    if(no1==no2):
        print("Both number ",no1,no2," are equal")
    elif no1<no2:
        print("Number ",no1 , " is minimum")
    else:
        print("Number ",no2," is minimum")
'''

def main():
    no1 = int(input("Enter first number = "))
    no2 = int(input("Enter second number = "))
    print("Minimum of 2 number = ",ChkMin(no1,no2))

if __name__=="__main__":
    main()