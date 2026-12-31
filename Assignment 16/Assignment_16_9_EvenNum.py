# Program to display first 10 even number

def ChkEven():
    Evenlist=[]
    cnt=1
    while len(Evenlist)!=10:
        if(cnt%2==0):
            Evenlist.append(cnt)
        cnt=cnt+1
    return Evenlist

def main():
    print("\nFirst 10 even numbers =")
    print(ChkEven())

if __name__=="__main__":
    main()
