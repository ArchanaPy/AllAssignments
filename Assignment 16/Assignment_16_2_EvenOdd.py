# Program to disply whether given number is even or odd

import threading

def ChkNum(No):
    if No%2==0:
        print(f"\nGiven number {No} is even")
    else:
        print(f"\nGiven number {No} is odd")

def main():
    Num= int(input("\nEnter a number = "))
     
    t1 = threading.Thread(target=ChkNum,args=(Num,))
    t1.start()
    t1.join()

if __name__=="__main__":
    main()
        
