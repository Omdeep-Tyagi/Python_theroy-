#function with parenthese
print("hello world") 

#variable
name= "omdeep" 
age=22
new_age=22.5
is_adult=False
print(name)

#input 
name=input("What is your name")
print("Hello "+name)


#type conversion : as all input come in form of string only
age=int(input("enter age"))  #return string

# float()
# str()
# bool()

print("age is "+age) #error : str and int cannot concatenate
#there for 
print("age is"+str(age))


#string
name="omdeep"
# name.method()

print(name.upper()) #give new str , not update original
name.find('mde') #return index else -1

print('m' in name) #True


# // float deveison
#  and , or , not  : logical opertor asse h yha par


#if else 
if age>=18:
    print("ok")
elif age<18 and age>3:
    print("thik")
else:
    print("no")



#loop

i=1
while i<=5:
    print(i)
    i+=1


for i in range(5):
    print(i)  # 0 to 4


#list : collection of item , any data type

marks=[87, "hello", 65, "hi"]

print(marks[-2]) #piche se ginti

print(marks[0:2])  # 0 and 1 index include only

for item in marks:
    print(item)

marks.append(99) #end mai add
marks.insert(0,99) # kahi bhi add
print(99 in marks)
print(len(marks))
marks.clear()


# break and continue m, ; semicolon lagaana h
 


#tuple : like list but immutable hota h 
marks=(96,58,24,58,58)
marks=96,58,24,58,58

# no indeexing here

marks.count(58)
marks.index(96)


#set: unique collection of item
marks={95,95,65,65,23}

# no indexing( so called unordered) , but loop ok


#dictionary : key value pair
marks={"eng":96, "maths":25}
print(marks["maths"])

marks["maths"]=65


#function
# 1. in built : int(), str()
# 2. module : related fun together : 
import math
print(dir(math)) 

from math import sqrt
print(sqrt(16))

from math import *


# 3. user defined
def fun_name(parameters):
    print("this is fun")

def print_sum(first, second=4):
    print(first+second)

print_sum(1,2)
print_sum(1)