fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "e" in x:
    newlist.append(x)
print(newlist)
# or in oneliner
newlist = [x for x in fruits if "a" in x]
print(newlist)

newlist = [x for x in fruits if x != "apple"]
print(newlist)
newlist = [x for x in fruits]
print(newlist)
# range(10) returns a sequence of numbers from 0 to 9
nums = [x for x in range(10)]
print(nums)

newlist = [x.upper() for x in fruits]
print(newlist)
# Return "orange" instead of "banana":
newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)

# Sort the list alphabetically
newlist = sorted(fruits)    
print(newlist)

# numbers list
numbers = [1, 3, 4, 2, 5, 15, 2, 10, 7, 6, 8, 9]
numbers.sort()  # Sort the list
print(numbers)  
numbers.sort(reverse = True)
print(numbers)

# this function returns, Closest to 50 first, farthest last.
def myfunc(n):
  return abs(n - 50)
numbers.sort(key = myfunc)
print(numbers)

# .sort(key = str.lower)
# key = str.lower makes the sort case-insensitive.
fruits = ["banana", "Orange", "Kiwi", "cherry"]
fruits.sort(key = str.lower)
print(fruits)
