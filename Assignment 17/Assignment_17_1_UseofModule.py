# Program which demonstrate use of Arithmetic Module

import Assignment_17_1_ArithemeticModule as arith

def main():
    print("\nEnter 2 number to perform arithemetic operation = ")
    Num1=int(input())
    Num2=int(input())

    print(f"\nAddition of {Num1} and {Num2}= ",arith.Addition(Num1,Num2))

    print(f"\nSubtraction of {Num1} and {Num2}= ",arith.Subtraction(Num1,Num2))

    print(f"\nMultiplication of {Num1} and {Num2}= ",arith.Multiplication(Num1,Num2))

    print(f"\nDivision of {Num1} and {Num2}= ",arith.Division(Num1,Num2))


if __name__=="__main__":
    main()