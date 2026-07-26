#test python functions

x = 78
y = 78.00
z = "78"
a = '78'
b = True
c = None

print(type(x))
print(type(y))
print(type(z))
print(type(a))
print(type(b))
print(type(c))

print(x + y)
print(z + a)

import sys
import keyword

print("python version: ",  sys.version_info)
print("python keyword: ",keyword.kwlist)
