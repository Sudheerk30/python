'''
Tokens --> Tokens are building blocks for a script.
ketwords,literals,indentifiers,punctuators,variables,operators.

keywords --> keywords are the reserved words in python.
there are 35 keywords in python,which have their own meaning.
if,else,for,while,True,False,None etc..
All keywords are lowercase except True,False,None


Variable --> It is a storage place holder.It is a named memory loacation.
which holds the value.
we can even underscore as a variable,we can start with uppercase and lowercase letters.
but we cannot start with a number,we also cannot have spaces in bteween
'''
'''
name = 'sudheer'
place = 'vizag'
batch = '10'
age = 22
print(name)
print(age)
#print(sudheer it raises syntax error as we didnot close the bracket
print(Batch) #Name error as we have given caps --> python is acse sensitive
email_id = 'sudheer9098gf@gmail.com'
print(email_id) #we use underscore to combine multiple words and also us underscore as a temporary variable

#True = 45 #cannot use kyewords as variable names
#print(True)
'''
'''
#multiassignment of variables
a=15
a,b=a,'codegnan'
print(a,a,b)
a,b=b,a
print(a,b)

a,b,c,d = 9,5,'cricket',True
print(d)
#a,b,c,d = 9,5,'cricket',true #raises nameerror
#print(d)
'''
'''
a,b = 10,15
print(a,b)'''

#Identifiers --> Names given to variables,functions,classes,modules..
#They also follows the rules of variables..the constants

"""Day 3"""

#literals --> these are the constants assigned to a variables

''''
Sport = 'football'
score = 4
team_avg = 10.5
Validation = False
print(Sport)
print(type(Sport))
'''


#punctuators --> They help us in storing data --> [],(),{}
#[]--> Lists, () --> Tuples, {} --> dictinaries and sets
#+,-,*,/,**,%(modulus),//
'''
price = 1250
discount = 0.10
tax = 0.05
final_bill = (price - (price*discount))
total_bill = (final_bill+ (final_bill*tax))
print(final_bill)
print(total_bill)'''


#Datatypes ---> Built-in datatypes ---> Numeric datatypes,Boolean datatype
#None type,Sequences (collections) -->Strings,lists,Tuples,Sets,Dictionaries(Mapping objects)
#Python by default allows type (Implicit)

#Numeric -->int,float,complex
#integer -->fixed quantities 0-9 --> base10

score = 200
print(score)
print(type(score))

#float --> discount,prices,temperature,averages...etc

avg = 50.45
print(avg)
print(type(avg))

#complex --> real and imaginary
'''
data = 5+i5
print(data)'''
#we dont use i we use j in python

data = 5+5j
print(data)
print(type(data))

#Boolean --> Used for vaidations True/False

game = True
print(game)
print(type(game))

#Typecasting--> converting one type to another type
#int --> float,complex,bool
#Every built-in datatype is a built-in function.

height = 6
b = float(height)
print(b)
print(type(b))
c=complex(height)
print(c)
print(type(c))
d=bool(height)
print(d)
print(type(d))

#float into
#int
#complex
#bool

#Boolean into
#int
#float
#complex

#Complex into
#Int
#float
#bool









