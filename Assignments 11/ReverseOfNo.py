# Program to find out reverse of number

def ReverseofNo(num):
    reverse=0
    while num>0:
       reverse=reverse*10 + (num%10)
       num= int(num/10)
    return reverse

def main():
    no = int(input("\nEnter a number= "))
    if(no==0):
        print("Number is zero")
    else:
        print("Number ",no, " reverse=",ReverseofNo(no))

if __name__=="__main__":
    main()