"""
a tuple is:
Ordered (we access elements by index)
Unchangeable (immutable) - we canot add/remove or change the values
Allows duplicates
Faster than a list
"""
#tuples use ()
fruits=("apple", "banana", "dragon fruit", "apple")
print(fruits)
print(len(fruits))
print(fruits[1])

#see if value is in tuple:
print("apple" in fruits) #True
print("orange" in fruits) #False

#count items in fruit
print(fruits.count("apple")) #2

#find index of element:
print(fruits.index("banana")) #1
#print(fruits.index("car")) #throws ValueError - if element is not in the tuple

#Loop through the tuple:
#with a while loop
index=0
while index<len(fruits):
    print(fruits[index])
    index+=1
#better
for fruit in fruits:
    print(fruit)
