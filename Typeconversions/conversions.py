#conversion of float into int,complex,bool
avg = 66.50
b = int(avg)
print(b)
print(type(b))

c=complex(avg)
print(c)
print(type(c))

d=bool(avg)
print(d)
print(type(d))



#Conversion of boolean into int,float,complex
bool = True
b = int(bool)
print(b)
print(type(b))

c=complex(bool)
print(c)
print(type(c))

d=float(bool)
print(d)
print(type(d))

#Conversion of complex into int,float,bool
var = 65+5j
c = int(var.real)
print(c)
print(type(c))

d = float(var.real)
print(d)
print(type(d))

h = bool(var)
print(h)
print(type(h))





