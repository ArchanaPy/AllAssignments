# Program to check numer is palindrome or not

def ChkPalindrome(num):
    reverse=0
    while num>0:
       reverse=reverse*10 + (num%10)
       num= int(num/10)
    return reverse

def main():
    no = int(input("\nEnter a number= "))
    if(no==0):
        print("Number is zero")
    elif no==ChkPalindrome(no):
        print("Number is palindrome")
    else:
        print("Number is not palindrome")

if __name__=="__main__":
    main()