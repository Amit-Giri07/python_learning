# str_num_a = input('Enter the first number: ')
# str_num_b = input('Enter the second number: ')

# num_a = float(str_num_a) #Convert string to float data type
# num_b = float(str_num_b)

# total = num_a + num_b

# print(total)

#🥨 Data Conversion

# s = '123'
# int_s = int(s)
# float_s = float(s)
# bool_s = bool(s) #--> True
# print(bool_s)

# 📃 Collection of data types
# 1️⃣List: 

# my_list = ['Wall', 'Ceiling', 'floor', 'ground']

# print(my_list)
# print(my_list[0]) # First element
# print(my_list[-1]) # Last element
# print(my_list[2]) # Third element
# print(my_list[0]) # First element

# my_list = ['Wall', 'Ceiling', 'floor', 'ground', 'Wall', 'Ceiling', 'floor', 'ground']

# print(my_list[:2]) #excluded index 2
# print(my_list[2:]) #includeed index 2
# print(my_list[1:2])
# print(my_list[::2])
# print(my_list[1:7:2])

###-----Operators/expression in list------------
# my_list = ['Wall', 'Ceiling', 'floor', 'ground']
# print('Wall' in my_list )
# print('wall' in my_list )
# print('Door' not in my_list )


#-----Popular function of List-------

# my_list = ['Wall', 'Ceiling', 'floor', 'ground']
# numbers = [10,20,30,40,40]
# print(len(my_list))
# print(sum(numbers))
# print(min(numbers))
# print(max(numbers))

#----------List methods (Built-In-Funcationality)----

# my_list = ['Wall', 'Ceiling', 'floor', 'ground']
# my_list2 = ['Wall', "Door"]
# my_list.append('Window')
# print(my_list)
# my_list.extend(my_list2)
# print(my_list)
# print(my_list.count('Wall'))
# my_list2.sort()

 
# 2️⃣ Tuple---------> Immutable Ordered Collection

# empty_tuple = {} ---# or tuple()
# print(empty_tuple)

# my_tuple = (12,18,14,5,4)
# print(my_tuple)
# print(min(my_tuple))
# print(sum(my_tuple))
# print(sorted(my_tuple))

# print(my_tuple.count(5))
# print(my_tuple.index(5))

# 3️⃣ Set--------- Mutable Unique Unordered Collection

# empty_set = set() 
# print(empty_set) 

# set_items = {10, 20, 10, 20, 'AB', 'BA', 'AB', True, False, True }

# print(set_items)




# 4️⃣ Dictonaries---------> Mapped Ordered Mutable Collection

# empty_dict = {} #or dict()

# dict_example = {'key1': 'value1',
#                 'key2': 'value2'}

# print(dict_example['key1'])


# my_str = "Hello World"
# split_variable = my_str.split()
# print(split_variable)

# my_list = ["Hello", "World"]
# join_my_list = ' '.join(my_list)
# print(join_my_list)
