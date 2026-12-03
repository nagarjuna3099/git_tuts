#dictionary {}
#dictionary  is mutable
#keys-->immutable type
#values---->any type

# numbers={}
# print(type(numbers))


# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
#     "user5":"basweer",
#     "user6":"vaishnavi"
# }
# print(my_dictionary)


# numbers=[2,3.5,"ramesh",True]
# print(numbers[2])


# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
#     "user5":"basweer",
#     "user6":"vaishnavi",
#     "user3":"vamshi",
#     "user4":"sumera",
#     "user3":"hemanth"
# }
# print(my_dictionary["user4"])
# print(my_dictionary["user3"])




# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# my_dictionary["user5"]="aishwarya"
# my_dictionary["user3"]="janaki"
# my_dictionary["USER4"]="Naveen"
# my_dictionary["user6"]="veena"
# print(my_dictionary)



#copy()


# original={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# duplicate=original.copy()
# print(original)
# print("-"*25)
# print(duplicate)



#get

# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# #print(my_dictionary["user4"])
# print(my_dictionary.get("user2"))




# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# print(my_dictionary["user6"])
# print(my_dictionary.get("user6"))
# print(my_dictionary.get("user6",0))



#clear()
# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# my_dictionary.clear()
# print(my_dictionary)



#keys()

# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# print(my_dictionary.keys())


#values()
# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# print(my_dictionary.values())


#items()
# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# print(my_dictionary.items())


#type conversion
# my_tuple=((8,5),(6,45),(89,23))
# conversion=dict(my_tuple)
# print(conversion)


#pop()
# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# result=my_dictionary.pop("user3")
# print(result)
# print("-"*35)
# print(my_dictionary)



# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# result=my_dictionary.pop("user6",None)
# print(result)
# print("-"*35)
# print(my_dictionary)



#update()
# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# my_dictionary.update({"user5":"charisma"})
# print(my_dictionary)


# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# anotherdictionary={
#     "user5":"charisma",
#     "user6":"Lokesh",
#     "user7":"phani"
# }
# my_dictionary.update(anotherdictionary)
# print(my_dictionary)
# print("-"*25)
# print(anotherdictionary)



#popitem()
#removes and returns the last inserted key-value pair as a tuple

# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# result=my_dictionary.popitem()
# print(result)
# print("-"*25)
# print(my_dictionary)


# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i in my_dictionary:
#     print(i)



# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i in my_dictionary.values():
#     print(i)
   



# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i in my_dictionary.items():
#     print(i)




# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i,j in my_dictionary.items():
#     print(i,j)
   
   



# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i in my_dictionary.keys():
#     print(i)




# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i in my_dictionary:
#     print(my_dictionary[i])
   
   



# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# for i in my_dictionary:
#     print(my_dictionary.get(i))
   
   

#del statement
# my_dictionary={
#     "user1":"saikiran",
#     "user2":"veena",
#     "user3":"anil",
#     "user4":"banu",
# }
# del my_dictionary["user3"]
# print(my_dictionary)



# dictionary={}
# dictionary["kind"]="being nice"
# print(dictionary)



# dictionary={}
# dictionary.update({"banu":"sun"})
# print(dictionary)


# Fruits = ["apple","banana","orange"]
# Fruits.clear()
# print(Fruits)

# txt="hello welcome to the python life"
# a=txt.capitalize()
# print(a)

# txt="5800"
# a=txt.isdigit()
# print(a)

# x=int(input("Enter a number"))
# if x>=90:
#     print("A grade")
# elif:
# x>=80:

# x="Enter the markss"
# if x>=90:
#   print("you got A grade")
# elif x>=80:
#   print("you got B+ grade")
# elif x>=70:
#   print("you got B grade")
# elif x>=60:
#   print("you got c grade")
# else:
#   print("you are fail")

# x="enter age"
# if x>=60:
#     print("you got pension")
# else:
#     print("you are not elegible for pension")

x = int(input("Enter your age: "))

if x >= 60:
    print("You got pension")
else:
    print("You are not eligible for pension")