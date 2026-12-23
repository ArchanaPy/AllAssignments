# To check whether number is divisible by 3 and 5

def DivisibleDemo(number):
    if number%3==0 and number%5==0:
        return True
    else:
        return False

def main():
    n= int(input("Enter a number = "))
    if(DivisibleDemo(n)):
        print("Given number = ", n, " is divisible by 3 and 5")
    else:
        print("Given number = ", n, " is not divisible by 3 and 5")

if __name__=="__main__":
    main()