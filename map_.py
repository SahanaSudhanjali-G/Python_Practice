#Converting map object to list
def double(val):
  return val*2
a = [1,2,3,4]
res = list(map(double, a))
print(res)
#map with lambda
a = [1,2,3,4]
res = list(map(lambda x: x**2, a))
print(res)
#map() with multiple iterables
a = [1,2,3]
b = [4,5,6]
res = map(lambda x, y: x + y, a, b)
print(list(res))
#Using map() with tuples
nums= (1,2,3)
res = tuple(map(lambda x: x + 2, nums))
print(res)
#String Manipulation with map()
name = ['sana' , 'anju', 'kumar']
res = list(map(str.upper, name))
print(res)
#Extracting first characters from strings using map()
res = list(map(lambda x: x[0], name))
print(res)
#Removing white spaces from strings
words = [' hi ', ' hello ']
res = map(str.strip, words)
print(list(res))
#Real World Example 
Celsius = [0,27,30,100]
Fahrenheit = map(lambda x: (x*9/5) + 32, Celsius)
print(list(Fahrenheit))
