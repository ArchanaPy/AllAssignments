def factorial(para1):
    if(para1==1):
        return para1
    else: 
        return (para1 * factorial(para1-1))

if(__name__=="__main__"):
    no1 = int(input("Enter the number whose factorial has to be draw= "))
    fact=1
    fact = factorial(no1) 
    print("Factorial of number ",no1, " = ",fact)

