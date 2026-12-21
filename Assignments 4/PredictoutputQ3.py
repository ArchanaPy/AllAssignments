lst=[10,20,30]
tpl=(10,20,30)

lst[0]=100
print(lst)

# Below line give an error , because tuple is not mutable , we can't modify values 

tpl[0]=100
print(tpl)