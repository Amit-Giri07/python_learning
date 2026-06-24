# for num in range(1, 5):
#     print(num)

# for num in range(2, 11, 2):
#     print(num)

# for num in range(40, 0, -10): # Generating sequence in decrement order
#     print(num) # 40, 30, 20, 10

# numbers = list(range(1, 5)) #converting into list
# print(numbers) # [1, 2, 3, 4]

# languages = ['Spanish', 'English', 'Russian', 'Chinese']

# for index, language in enumerate(languages):
#     print(f"Index {index} and language {language}")

# developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
# ids = [1, 2, 3, 4]

# print(list(zip(developers, ids)))



#---------------List Comprenhension------

# even_numbers = [num for num in range(21) if num % 2 ==  0]
# print(even_numbers)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
# print(result)

# words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

# def is_long_word(word):
#     return len(word) > 4

# long_words = list(filter(is_long_word, words))
# print(long_words)

# names = ['Suman', 'Amit', 'Nitesh', 'Anjal', 'bee']

# def is_name_long(name):
#     return len(name) > 4

# result = list(filter(is_name_long, names))
# print(result)



numbers = [1, 2, 3, 4, 5]

square = lambda x: x ** 2
squared_numbers = list(map(square, numbers))
print(squared_numbers)