# Program to display pattern upto given number

def DisplayPattern():
    Num= int(input("\nEnter a number = "))
    print("\nDisplay Pattern is as follows = \n")
    for i in range(1,(Num+1)):
        for j in range(1,(Num+1)):
            print("*",end=" ")
        print("\n")

if __name__=="__main__":
    DisplayPattern()
    