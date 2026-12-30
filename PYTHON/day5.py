'''
#int,float,bool,complex can perform arithemetic operations
print(2+4.5+True+35+2+5j)
print(2+4.5+False-35+2+5j)
'''
##Sequence Types--> Lists,Strings,Tuples,Sets,FrozenSets,Mapping (Dict)

#Sequence is a collection of objects (same/different)

#Lists--> A list is a Mutual,Ordered,Indexed,Heterogenous Sequence types
'''
a=subjects=[]
print(a)
print(type(a))
print(len(a))
'''
a=subjects=['Python',1.5,'Mysql',1.5,'Aptitude',1.5]
'''
print(a)
print(type(a))
print(len(a))
print(a[5])  #len means length of no.of items in a collection
print(a[4])  #indexing start from 0 to (n-1) {index should be in [] only}
'''
#Mutable--> we can modify the elements in the collection
a[2]='Mathematics'
'''
print(a)
'''
#Typecasting for above lists --> int,float,complex,bool
'''
print(int(a))
print(float(a))
print(complex(a))
'''
'''
print(bool(a))
print(bool([]))
print(bool([0]))
print(bool(0))
'''

#Strings --> Sequence of unicode characters,where we use single,double
#Strings are Indexed,Ordered,Immutable sequence

a=name='Codegnan'
b=place="Vizag"
'''
print(a)
print(type(a))
print(len(a))
print(name[2])
'''
'''
print(int(a))
'''
'''
print(float(a))
'''
'''
print(complex(a))
'''
'''
print(bool(a))
'''
'''
print(list(a))
c='12.45'
d=float(c)
print(d)
print(type(d))
'''
'''
c=[1,2,3]
d=str(c)
print(d)
print(len(c))
print(len(d))
'''
#Tuples --> It is an Indexed,Ordered,Immutable sequence we use parenthesis to denote the data
e=data=(1,2.5,'Codegnan')
'''
print(e)
print(type(e))
print(len(e))
print(data[1])
'''
#print(int(e))
#print(float(e))
print(bool(e))
print(str(e))
print(list(e))
f=data=list(data)
g=data[2]='Ram'
print(g)
