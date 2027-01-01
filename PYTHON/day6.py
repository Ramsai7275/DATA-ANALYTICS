#Every builtin datatype is a builtin function
# Sets,FrozenSets and Mapping (Dictionaries)
#Sets --> A Set is an unique collection of similar or disimilar elements
#we use set() to create a set.When we start inserting the elements --> {} by separating commas.
#A set is an Unordered collection,Mutable,Unindexed
'''
a=data=set()
print(a)
print(len(a))
print(type(a))

a=data=set((1,2,3,4,5,3,4))
print(a)
print(len(a))

b=subjects={123,456,789}
print(b)
print(type(b))
print(len(b))

#Typecasting ---> Set ---> int,float,bool,str,list,tuple...
{#here also the intial result will be came with bool only...}
'''
'''
c= list({1,2,3,4,5,4,3})
print(c)
print(type(c))
print(len(c))

d=tuple(c)
print(d)
print(len(d))
e=str(c)
print(e)
print(type(e))
print(len(e))
'''
'''
#Frozenset --> FrozenSets are immutable, Unindexed,Unordered,Unique values
f=frozenset((1,2,3,4,5,4,3))
print(f)
print(type(f))
print(len(f))
'''

#Mapping objects (Dictionaries) --> Ordered,Mutable collection,we have key-value pairs
#keys must be unique and indexed by keys
#Values can be duplicates

a=user={'id':'164',
              'name':'Ram',
              'place':'VSP'}
print(a)
print(len(a))
print(user['name'],user['place'])

#Typecasting for dictionary --> bool,set,list,tuple,str,frozenset...
b=bool(a)
print(b)      #boolean doesn't have a length
c=set(a)
print(c)
print(len(c))
d=list(a)
print(d)
print(len(d))
e=tuple(a)
print(e)
print(len(e))
f=str(a)
print(f)
print(len(f))
g=frozenset(a)
print(g)
print(len(g))
h=set(a)
print(h)
print(len(h))
'''



