# Program to check count of digit in given number

def CountDigit(num):
    cnt=0
    while num>0:
        num= int(num/10)
        cnt=cnt+1
    return cnt

def main():
    no = int(input("\nEnter a number = "))
    if(no==0):
        print("Number ",no, " contain 1 digit")
    else:
        print("Number ",no," conatcin ",CountDigit(no))

if __name__=="__main__":
    main()