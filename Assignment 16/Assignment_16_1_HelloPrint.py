# Program to display Heelo from fun in Fun function
import threading


def Fun():
    print("Hello from ",threading.current_thread().name)

def main():
    t1=threading.Thread(target=Fun)
    t1.start()
    t1.join()
    

if __name__=="__main__":
    main()
