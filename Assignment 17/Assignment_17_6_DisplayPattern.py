# Program to display pattern upto given number

def main():
    Num= int(input("\nEnter a number = "))
    for i in range((Num+1),1,-1):
        for j in range(1,i):
            print("*",end=" ")
        print("\n")

if __name__=="__main__":
    main()