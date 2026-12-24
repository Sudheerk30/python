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

a,b = 10,15
print(a,b)

#Identifiers --> Names given to variables,functions,classes,modules..
#They also follows the rules of variables..




