#for check datatype we can use type() function

a = 3.4
b= "Shakil"
c= [1,2,3,4,5]
d= {"name": "Shakil", "age": 25}
e= True
f= 2+3j
g= {"Shakil": 25, "Dhaka": "Bangladesh"}
h= {1,2,3,4,5}
i= (1,2,3,4,5)
j= 10
k= None
l= frozenset({1,2,3,4,5}) #we use frozenset for make immutable set. means  noramlly our set is mutable but we can make it immutable by using frozenset.



print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))
print(type(k))
print(type(l))
