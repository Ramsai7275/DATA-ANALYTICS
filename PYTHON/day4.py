#float into int,complex,bool

a=weight=62.08
b=int(a)
c=complex(a)
d=bool(a)
print(a)
print(type(a))
print(b)
print(c)
print(d)

####################################################

#bool into int,float,complex

valid=False
print(valid)
print(type(valid))
print(int(valid))
print(float(valid))
print(complex(valid))

##################################################

#complex into int,float,bool
a=72+10j
print(int(a.real))
print(float(a.real))
print(bool(a))
