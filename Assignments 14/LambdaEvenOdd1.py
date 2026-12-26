# Program to check even or odd

'''
def ChkEvenOdd(no1):
    return (no1%2!=0)
'''

ChkEvenOdd= lambda no1: no1%2!=0

def main():
    num= int(input("Enter a number = "))
    if(ChkEvenOdd(num)==True):
        print(num ," is Odd")
    else:
        print(num ," is even")

if __name__=="__main__":
    main()