# To find out all even numer upto user given number

def EvenNumUptoGivenNo(num):
    evenlist = list()
    i=1
    while i<=num:
        if i%2==0:
            evenlist.append(i)
        i=i+1
    return evenlist

def main():
    n= int(input("\nEnter number = "))
    print("Even numbers upto ", n, " is =",EvenNumUptoGivenNo(n))

if __name__=="__main__":
    main()
