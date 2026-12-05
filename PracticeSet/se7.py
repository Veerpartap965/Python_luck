thistuple=("apple","orange","cheery")
# print(thistuple)
# print(len(thistuple))
# print(type(thistuple))

# print(thistuple[1:])
# print(thistuple[-1:])
# print(thistuple[1:3])
# print(thistuple[-1:3])


# Access the list
# y = list(thistuple)
# y[1]= "kiwi"

# thistuple= tuple(y)
# print(thistuple)

# fruits = ("apple", "banana", "cherry")

# (green, yellow, red) = fruits

# print(green)
# print(yellow)
# print(red)

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)