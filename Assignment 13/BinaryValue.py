# Program to display binary values of given number 

def binaryvalues(num):
    if(num>1):
        binaryvalues(num//2)
    print(num%2,end=" ")


def main():
    no= int(input("\nEnter a number = "))
    for i in range(1,(no+1)):
        binaryvalues(i)
        print(end=" ")

if __name__=="__main__":
    main()
