# Program to display maximum of 3 number

ChkMax = lambda x,y,z: x if(x>y and x>z) else (y if y>z else z)

def main():
    no1 = int(input("\nEnter first number = "))
    no2 = int(input("\nEnter second number = "))
    no3 = int(input("\nEnter third number = "))
    print("\nMaximum of 3 number = ", ChkMax(no1,no2,no3))

if __name__=="__main__":
    main()