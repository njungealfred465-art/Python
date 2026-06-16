#pythondictionary
person={
    "firstname":"John" ,
    "Secondname":"Doe" ,
    "age":22 ,
    "salary":44000 ,
    "favourite_colors" :["blue","green"]
}
print(person)
#accesing key value
print(person["firstname"])
print(person["salary"])

#update key value
person["age"]=34
print(person)

person["firstname"]="ALfred",
person["Secondname"]= "Gathu" ,
print(person)

 #adding a new value there
person["passport"]="g00001111" , 
print(person)

#delete the salary
del person["salary"]
print(person)
del person["firstname"]
print(person)