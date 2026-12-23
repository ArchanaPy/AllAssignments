# To display multiplication of given table

def MultiplicationTable(no):
    t=1
    mul=list()
    while t!=11:
        mul.append(t*no)
        t=t+1
    return mul

def main():
    no = int(input("\nEnter number to display table of that number= "))
    multable=list()
    multable = MultiplicationTable(no)
    print("\n")
    print("Multiplication table of no ", no , " is = ")
    for i in multable:
        print(i)

if __name__=="__main__":
    main()
    
