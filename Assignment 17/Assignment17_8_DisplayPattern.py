# Program to display pattern

def main():
    num = int(input("\nEnter a number = "))
    for i in range(1,(num+1)):
        for j in range(1,(i+1)):
            print(j,end=" ")
        print("\n")


if __name__=="__main__":
    main()