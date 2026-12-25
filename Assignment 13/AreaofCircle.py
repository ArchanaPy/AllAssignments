# Program to Find out area of circle

def CircleArea(radius):
    return (3.14*radius*radius)

def main():
    r = int(input("\nEnter radius of circle = "))
    print("\nArea of circle = (3.14*", r,"*",r,") = ",CircleArea(r))

if __name__=="__main__":
    main()
