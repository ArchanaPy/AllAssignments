# Program to Find out area of rectangle

def RectangleArea(length,breadth):
    return (length*breadth)

def main():
    l = int(input("\nEnter length of rectangle = "))
    b = int(input("\nEnter breadth of rectangle = "))
    print("\nArea of rectangle = (", l,") * (",b,") = ",RectangleArea(l,b))

if __name__=="__main__":
    main()