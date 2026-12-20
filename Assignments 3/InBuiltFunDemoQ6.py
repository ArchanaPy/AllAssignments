import sys

No = input("Enter the value = ")
print("type of given value = ",type(No))
print("Memory Address of given value = ",id(No))
print("Size of given value = ", sys.getsizeof(No))
print("\n")


# As everytime the value entered by user is string so for other data type we have to do type casting
# for eg for int

No = int(input("Enter the number = "))
print("type of given value = ",type(No))
print("Memory Address of given value = ",id(No))
print("Size of given value = ", sys.getsizeof(No))
print("\n")

# for eg for float
No = float(input("Enter the number = "))
print("type of given value = ",type(No))
print("Memory Address of given value = ",id(No))
print("Size of given value = ", sys.getsizeof(No))


