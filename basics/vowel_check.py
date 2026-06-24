words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

for word in words:
    for letters in word:
        if letters.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letters}'")
            break
    else:
        print(f"'{word}' has no vowel")