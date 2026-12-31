# Program to perform addition of 2 number
import threading
import queue

q= queue.Queue()

def Add(No1,No2):
    AddResult=No1+No2
    q.put(AddResult)
    
def main():
    print("\nPlease enter 2 numbers")
    No1= int(input())
    No2=int(input())

    AddThread = threading.Thread(target=Add,args=(No1,No2,))
    AddThread.start()
    AddThread.join()

    print(f"\nAddition of {No1} and {No2}= ",q.get())

if __name__=="__main__":
    main()
