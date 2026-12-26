# Program to display cube of number

NumCube = lambda num: (num*num*num)

def main():
    n=(int)(input("\nEnter a number = "))
    print("\n Cube of number ",n," = ",NumCube(n))

if __name__=="__main__":
    main()