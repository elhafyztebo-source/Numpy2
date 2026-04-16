#---------------------------------
#--Numpy => compare data and type--
#----------------------------------

import numpy as np 

mylist = ([1, 2 , 3 , 4 , 5])
my_array = np.array([1, 2 , 3 , 4 , 5])

print(mylist)
print(my_array)

print("#" * 50)

print(mylist[0])
print(my_array[1])

print("#" * 50)

print(id(mylist[0]))
print(id(mylist[1]))

print(id(my_array[0]))
print(id(my_array[1]))

print("#" * 50)

my_list_of_data_two = [1 , 2 , "A", "B", True, 10.50]
my_array_of_data_two = np.array ( [1 , 2 , "A", "B", True, 10.50])

print(my_list_of_data_two)
print(my_array_of_data_two)

print("#" * 50)

print(my_list_of_data_two[1])
print(my_array_of_data_two[1])

print("#" * 50)

print(type(my_list_of_data_two[0]))
print(type(my_array_of_data_two[0]))
