# Program to find out reverse of number

no = int(input("\nEnter a number = "))
if(no==0):
    print("Number is 0")
else:
    print("Reverse of number = ")
    while no>0:
        print(no%10)
        no= int(no/10)
        
