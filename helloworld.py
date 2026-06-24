# # print("Hello, World")


# # string = "hello world"
# # num_int = 10
# # a = 10
# #print(type(string)) #Type function -> To check type of function
# # print(type(num_int))
# # print(type(a))

# #------------ String Formatting----------- 
# #after  python 3.6.6 

# # user = "Amit"
# # print(f'My name is {user}') 

# # #OR befor python 3.6.6 .format()

# # print('My name is {}'.format(user))

# # Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

# # User Stories:

# # You should have a function named create_character.
# # The function should accept, in order, a character name followed by three stats: strength, intelligence, and charisma.
# # The character name should be validated:
# # If the character name is not a string, the function should return The character name should be a string.
# # If the character name is an empty string, the function should return The character should have a name.
# # If the character name is longer than 10 characters, the function should return The character name is too long.
# # If the character name contains spaces, the function should return The character name should not contain spaces.
# # The stats should also be validated:
# # If one or more stats are not integers, the function should return All stats should be integers.
# # If one or more stats are less than 1, the function should return All stats should be no less than 1.
# # If one or more stats are more than 4, the function should return All stats should be no more than 4.
# # If the sum of all stats is different than 7, the function should return The character should start with 7 points.
# # If all values pass the verification, the function should return a string with four lines:
# # the first line should contain the character name
# # lines 2-4 should start with the stat abbreviation, STR, INT or CHA (in this order), then a space, and then a number of full dots (●) equal to the value of the stat, and a number of empty dots (○) to reach 10. Example: if the value of strength is 3 there must be 3 full dots followed by 7 empty dots. The dots are given in the editor.
# # Here's the string that should be returned by create_character('ren', 4, 2, 1):

# # Example Code
# # ren
# # STR ●●●●○○○○○○
# # INT ●●○○○○○○○○
# # CHA ●○○○○○○○○○
# # note: while str and int are common abbreviations for the stats, remember that those are reserved keywords in Python and should not be used as variable names.

# # Tests:
# # Waiting:1. You should have a function named create_character.
# # Waiting:2. When create_character is called with a first argument that is not a string it should return The character name should be a string.
# # Waiting:3. When create_character is called with a first argument that is a string it should not return The character name should be a string.
# # Waiting:4. When create_character is called with a first argument that is an empty string, it should return The character should have a name.
# # Waiting:5. When create_character is called with a first argument that is not an empty string, it should not return The character should have a name.
# # Waiting:6. When create_character is called with a first argument that is longer than 10 characters it should return The character name is too long.
# # Waiting:7. The create_character function should not say that the character is too long when it's not longer than 10 characters.
# # Waiting:8. When create_character is called with a first argument that contains a space it should return The character name should not contain spaces.
# # Waiting:9. When create_character is called with a first argument that does not contain a space it should not return The character name should not contain spaces.
# # Waiting:10. When create_character is called with a second, third or fourth argument that is not an integer it should return All stats should be integers.
# # Waiting:11. When create_character is called with a second, third and fourth argument that are all integers it should not return All stats should be integers.
# # Waiting:12. When create_character is called with a second, third or fourth argument that is lower than 1 it should return All stats should be no less than 1.
# # Waiting:13. When create_character is called with a second, third and fourth argument that are all no less than 1 it should not return All stats should be no less than 1.
# # Waiting:14. When create_character is called with a second, third or fourth argument that is higher than 4 it should return All stats should be no more than 4.
# # Waiting:15. When create_character is called with a second, third and fourth argument that are all no more than 4 it should not return All stats should be no more than 4.
# # Waiting:16. When create_character is called with a second, third or fourth argument that do not sum to 7 it should return The character should start with 7 points.
# # Waiting:17. When create_character is called with a second, third and fourth argument that sum to 7 it should not return The character should start with 7 points.
# # Waiting:18. create_character('ren', 4, 2, 1) should return ren\nSTR ●●●●○○○○○○\nINT ●●○○○○○○○○\nCHA ●○○○○○○○○○.
# # Waiting:19. When create_character is called with valid values it should output the character stats as required.


# def create_character(name, strength, intelligence, charisma):
#     full_dot = '●'
#     empty_dot = '○'
    
#     # 1. Fixed 'string' to 'str'
#     if not isinstance(name, str):
#         return 'The character name should be a string'
    
#     # 2. Fixed '=' to '=='
#     if name == "":
#         return 'The character should have a name'
    
#     if len(name) > 10:
#         return 'The character name is too long'

#     # 3. Fixed missing quotes around the string
#     if " " in name:
#         return "The character name should not contain spaces"
        
#     stats = [strength, intelligence, charisma]

#     for stat in stats:
#         if not isinstance(stat, int) or isinstance(stat, bool):
#             # 4. Fixed typo: 'integer' -> 'integers'
#             return 'All stats should be integers'

#     for stat in stats:
#         if stat < 1:
#             return "All stats should be no less than 1"

#     for stat in stats:
#         if stat > 4:
#             return "All stats should be no more than 4"
    
#     if sum(stats) != 7:
#         return "The character should start with 7 points"
        
#     # 5. Added the missing character sheet generation logic:
#     str_bar = full_dot * strength + empty_dot * (10 - strength)
#     int_bar = full_dot * intelligence + empty_dot * (10 - intelligence)
#     cha_bar = full_dot * charisma + empty_dot * (10 - charisma)
    
#     return f"{name}\nSTR {str_bar}\nINT {int_bar}\nCHA {cha_bar}"

# programming_language = ['Java', 'Python', 'C', 'C++']

# print('C' in programming_language)

# elements = [1, 2, 3, 4, 5]
# print(elements.pop(1))
# print(elements)
# print(elements.insert(1, 2))

# secret_number = 4
# guess = 0

# while guess != secret_number:
#     guess = int(input('Guess the number (1-5): '))
#     if guess != secret_number:
#         print('Wrong!, Try again.')

# print('You got it..')

