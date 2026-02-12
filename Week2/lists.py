# student_1 = 23
# student_2 = 25
# student_3 = 27

# Using lists

# students_age = [23,25,27,30.5,"My age is 26"]
# print(students_age)
# print(students_age[4])

#slicing

# my_list = ["p","y","t","h","o","n"]
# print(my_list[:])
# print(my_list[2:-2])
# print(my_list[-2:2])

# Using .append Method/Adding items in a list

# numbers=[1,2,3,4,5,6,7,8]
# numbers.append(10)
# print("List after append:",numbers)

# Using .extend Method/ adding list of items to another list

# old_numbers = [1,3,5,7,9]
# print(old_numbers)
# even_numbers = [2,4,6,8]
# print(even_numbers)

# old_numbers.extend(even_numbers)
# print("List after extend:",old_numbers)
# even_numbers.extend(old_numbers)
# print("List after extend:",even_numbers)

# # Change items in a list/ using = operator

# languages=['Python','Java','React','JavaScript','C#','C++','Flatter','Go']
# languages[2]= 'React Native' 
# print(languages)

# Using del statement to remove one or many items in a list

# languages=['Python','Java','React','JavaScript','C#','C++','Flatter','Go']
# # del languages[3]
# # del languages[-1]
# del languages[2:-2]

# print("List after delete:", languages)

# Using .remove method/ remove item from a list
# languages=['Python','Java','React','JavaScript','C#','C++','Flatter','Go']
# languages.remove('C#')
# print(languages)

# 1. Create list 

my_list = []
print(my_list)

# 2. Append elements

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("List after append:", my_list)

# 3. insert 15 at the second position

my_list.insert(1, 15)
print("List after insert:", my_list)


# 4. Extend my_list
my_list.extend([50,60,70])
print("List after extend:", my_list)

# 5. Remove last element

my_list.pop()
print(my_list)

# 6. Sort my_list in ascending order

my_list.sort
print(my_list)

# 7. Print index of value 30
index_30 = my_list.index(30)
print("Final list:", my_list)
print("Index of 30:", index_30)