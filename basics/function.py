# def fahrenheit_to_celsius(fahrenheit):
#     return (fahrenheit - 32) * 5 / 9

# print(fahrenheit_to_celsius(96))
# print(fahrenheit_to_celsius(273))
# print(fahrenheit_to_celsius(180))

# def my_function(fname): #fname is parameter
#     return(fname + " Giri")

# print(my_function("Amit")) #"Amit" is argment

#-------------Multiple Argument-------------
# def name(fname, lname):
#     print(fname + " " + lname)
# name("Amit", "Giri")

#------------Default arg---------------

# def my_function(country= "Nepal"):
#     print("I am from ",country)

# my_function("India")
# my_function()


#------------------------key, value argument---------------
# def my_function(animal, name):
#     print("I have a",animal)
#     print("My", animal + "'s name is", name)

# my_function(animal = "Dog", name = "Kale")

# def outer_fun():
#     msg = 'Hello there'
#     res = ''

#     def inner_fun():
#         nonlocal res
#         res = "Hi"
#         print(msg)
    
#     inner_fun()
#     print(res)
# outer_fun()

# def caesar(text, shift, encrypt=True):

#     if not isinstance(shift, int):
#         return 'Shift must be an integer value.'

#     if shift < 1 or shift > 25:
#         return 'Shift must be an integer between 1 and 25.'

#     alphabet = 'abcdefghijklmnopqrstuvwxyz'

#     if not encrypt:
#         shift = - shift
    
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
#     encrypted_text = text.translate(translation_table)
#     return encrypted_text

# def encrypt(text, shift):
#     return caesar(text, shift)
    
# def decrypt(text, shift):
#     return caesar(text, shift, encrypt=False)

# encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
# decrypted_text = decrypt(encrypted_text, 13)
# print(decrypted_text)


# import pdb
#---------IDE debugging--------------
# Many Integrated Development Environments (IDEs)
# offer advanced debugging tools, 
# such as breakpoints, step execution, 
# and variable inspection.
def divide(a, b):
    # pdb.set_trace()
    result = a/b
    return result

print(divide(4, 2))
print(divide(10, 2))