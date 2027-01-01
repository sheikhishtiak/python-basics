vowel_list = ["a", "e", "i", "o", "u"]


user_input = input("Enter a word: ")


def count_vowels(text):
    total_vowels = 0
    for letter in text:
        if letter.lower() in vowel_list:
            total_vowels += 1
    return total_vowels


print(count_vowels(user_input))
