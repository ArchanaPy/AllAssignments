# Program to check greater number between 2 given number

def ChkGreater(no1,no2):
    if no1>no2 : 
        return no1
    else:
        return no2

def main():
    v1 = int(input("Enter 1 number = "))
    v2= int(input("Enter 2 number = "))
    if v1==v2:
        print("Both given number ",v1," & " ,v2," are equal")
    else:
        print("Greater number between ",v1," & " ,v2," is = ", ChkGreater(v1,v2))

if(__name__=="__main__"):
    main()