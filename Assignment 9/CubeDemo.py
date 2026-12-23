# To find out cube of given number 

def CubeDemo(num):
    return num*num*num

def main():
    n = int(input("Enter number to find out cube : "))
    print("Cube of number ",n, " = ",CubeDemo(n))

if __name__=="__main__" : 
    main()