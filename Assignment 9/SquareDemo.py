# To find out square of number 

def SquareDemo(num):
    return num*num

def main():
    n = int(input("Enter number to find out square : "))
    print("Square of number ",n, " = ",SquareDemo(n))

if __name__=="__main__" : 
    main()