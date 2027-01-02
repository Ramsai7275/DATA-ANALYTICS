#Operators -->Operators perform operations over operands
#Arithmetic Operators -->+,-,*,/(float division),//(flooring division),%(Modulus),**(exponential)
#Comparison Operators (Relational Operators)
#Assignment Operators
#Logical Operators -->and,or,not
#Identity Operators -->is,is not
#Membership Operators -->in,not in
#Bitwise Operators
'''
a=price=44
b=quantity=2
c=price=45
d=quantity=7
print(a*b)
print(a/b) #result in float
print(a//b) #result in int
print(a%b) #result in remainder
print(a**b)

print(c*d)
print(c/d) #result in float
print(c//d) #result in int
print(c%d) #result in remainder
print(c**d)
'''

#Comparison Operators (Relational Operators)
# <,>,<=,>=,==,!= result is always boolean
'''
print(45>35)
a=price=1500
b=max_price=5000
print(b<a)
#print('Ram' > 25) -->leads to type Error because it should be valid.
print(4%2==0) # Arithmetic with comparison
print(250//10 !=2)
c=attendance=80
d=daily_exam=75
e=ai_interview=65
f=placement_eligibility= True
print(c >=75)
'''
#Assignment Operators --> These operators help us to assign, update the values
# =,+=,-=,*=,/=,%=,//=,**=
'''
x,y =9,25
x+=y        #x=x+y
print(x)
print(y)
#print(x-=y)   SYNTAX ERROR
name,subject = 'Saketh','Python'
print(name,subject)
name+=subject
print(name)
data='new'
subject='python'
print(data>subject) #alphabetical order (not word length,first letter order)
print(data<subject)
print('new'>'python')
print(ord('B')) #ASCII values for capital letters -->65-90
print(ord('b')) #ASCII values for small letters -->97-122
print(ord('0')) #symbols,digits only consider 0 to 9 -->48-57
'''
#Logical Operators --> They rely on multiple conditions --> and, or, not
#and --> needs all conditions to be satisfied
#or --> any one condition to be satisfied.
'''
name = 'codegnan'
place = 'vizag'  #here v is greater than c as per alphabetical order
print(25>12 and name>place)
#attendance=70;daily_exam=50;project_score=65
#print(attendance >= 75 and daily_exam >= 70 and project_score>=75)
a=attendance=70
b=daily_exam=80
c=project_score=85
print(a >= 75 and b >= 70 or c >=75) #(here False U True becomes True)
print(not(attendance >= 75))
'''
#Membership Operators -> check for the existance in a collection
#in,not in
'''
student = 'Ram'
batch =['pavan','Ram','haritha','Ajay','Srinu']
print(student in batch)
print('24' in '245') #Numeric strings
print(24 in [1,2,24])
print('name' in {'name':'codegnan'}) #dictionary only indexed with keys
#print(24 in range(1,25))
'''
#Identity Operators -> These operators will help us to verify the identity of an object
#--> it refers memory location
#is , is not -->id()
'''
a=25
b=25
print(id(a),id(b))
print (a is b)
print(id(23.4))
print(12.5 is 14.2)

a=[1,3,4]
b=a
#print(b)
#print(id(a))
#print(id(b))
#print(a is b)
c=[1,3,4]
print(a==c)
print(id(a))
print(id(c))
print(a is c)
print(a is not c)
'''

#Bitwise Operators -->Perform bitwise operations ---> &(and),|(or),^(Xor)
print(5&3)
print(5|3)
print(5^3)
