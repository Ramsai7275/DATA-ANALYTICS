
#Input formatting --> accept input from user --> input()
'''a=name = input("Enter a value:")
print(a)
print(type(a))
'''
#input() function can accept any type but the result is always --> str

#Integer input
'''
b=score = int(input("Enter the score:"))
print(b)
print(type(b))
'''

#Float input
'''
name = input()
score = int(input("Enter the score:"))
price = float(input("Enter the price:"))
print(price)
'''
'''
discount=0.1
gst=0.05

a=price=float(input())
b=discount=float(input('Enter the discount'))
c=gst=float(input('Enter the GST'))
d=discounted_price = a-(a*b)
e=final_price = d+(d*c)
print(final_price)
'''

#Multiple integer inputs
'''age,score,marks = map(int,input().split())      #space separated values
print(age)
print(score)
print(marks)

age,score,marks = map(int,input().split(','))      #comma separated values
print(age)
print(score)
print(marks)
'''
#group of strings
'''
name,subject = map(str,input().split(','))      #comma separated values
print(name,subject)
'''

#List of integers
ages = list(map(str,input().split(',')))
print(ages)
