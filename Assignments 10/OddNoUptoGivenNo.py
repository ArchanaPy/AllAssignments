# To find out all odd numer upto user given number

def OddNumUptoGivenNo(num):
    oddlist = list()
    i=1
    while i<=num:
        if i%2!=0:
            oddlist.append(i)
        i=i+1
    return oddlist

def main():
    n= int(input("\nEnter number = "))
    print("Even numbers upto ", n, " is =",OddNumUptoGivenNo(n))

if __name__=="__main__":
    main()
