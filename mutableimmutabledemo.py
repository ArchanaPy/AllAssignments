a=10
b=10
# here a and b ppoint to same object which is immutable , so id() function will return same address
print(id(a)==id(b))

# here a and b contain values in list format , whose value is mutable so 
# id() function point to different address for a and b
a=[10]
b=[10]
print(id(a)==id(b))
