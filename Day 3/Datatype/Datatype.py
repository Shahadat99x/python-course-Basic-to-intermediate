
"""
There are two type of datatypes in Python: oen is : 1 Mutable and other is : Immutable
#Mutable datypes those datatype which can be changed after creation . example list, set, dictionary etc.

#Immutable datypes can not change after creation . example string, number, tuple etc.

we can check check what it actully changed or not. using id() function.

"""

# example of mutable datatype
list = [1,2,3,4,5]
print(id(list))


list = [1,2,3,4,5]
print(id(list))
print(list)

# example of immutable datatype
tuple = (1,2,3,4,5)
print(id(tuple))
try:
    tuple[0] = 10
except TypeError as e:
    print("Error:", e) 
print(id(tuple))
print(tuple)
