# Program to perform addition of 2 number
import threading
AddResult=0

def Add(No1,No2):
    global AddResult
    AddResult=No1+No2
    
def main():
    print("\nPlease enter 2 numbers")
    No1= int(input())
    No2=int(input())

    AddThread = threading.Thread(target=Add,args=(No1,No2,))
    AddThread.start()
    AddThread.join()

    print(f"\nAddition of {No1} and {No2}= ",AddResult)

if __name__=="__main__":
    main()