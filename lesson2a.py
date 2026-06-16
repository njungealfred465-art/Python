# python list 
cars=["Honda","Mazda","Mercedes","volkswagon","Surf"]
# show output 
print(cars)
# print item at a given index
# NB we count from zero index 
print(cars[3])
print(cars [2])

# apending new items 
# NB: adds at the end of the list 
cars.append("BMW")
print(cars)
cars.append("Brabus")
print(cars)
# slicing 
print(cars[0:2])
print(cars[1:4])

# insterting item at a given  index
cars.insert(2,"Toyota")
print(cars)

cars.insert(3,("range rover"))
print(cars)
