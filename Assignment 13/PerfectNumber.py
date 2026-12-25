# To check number is perfect number or not 

def ChkPerfect(num):
    sum=0
    for i in range(1,num):
        if num%i==0:
            sum=sum+i
    return sum

def main():
    no= int(input("\nEnter a number = "))
    s = ChkPerfect(no)
    if no==s:
        print("\n Given number ",no ," is perfect")
    else:
        print("\n Given number ",no ," is not perfect")

if __name__=="__main__":
    main()
