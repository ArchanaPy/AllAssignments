# Program to display Marvellous String 5 times

import threading


def DisplayStr():
    print("Marvellous")

def main():
    for i in range(5):
        DisplayThread = threading.Thread(target=DisplayStr)
        print("Thread Id= ",threading.get_ident())
        DisplayThread.start()

    DisplayThread.join

if __name__=="__main__":
    main()