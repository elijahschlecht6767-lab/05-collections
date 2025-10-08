name = "joey" #stores a single value
age = 15
#A colletion is gonna store multible veriabls
 
#A list - []
games = ["deadspace", "silksong", "oneshot", "pokemon scarlet"]
print(games)
#acces a specific one
#single item
print(games[1]) #list starts with 0
#specific ones
print(games[0:2])
#can also use the step functions
print(games[0:4:2])
 
#this will crash
#print(games[4])
 
#you can know how long a list is
print(len(games))
#get the last one
print(games[-1]) #the python way
print(games[len(games)-1])
 
#looping through a list
for game in games:
    print(games)
 
#find availible methods
print(dir(games))
#print help docs
print(help(list))
 
games.reverse()
print(games)
games.sort()
print(games)
 
#see if an item is in the list
print(f"is silksong in the list: {"silksong" in games}")
print(f"is mario in the list: {"mario" in games}")