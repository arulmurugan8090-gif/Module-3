# Strings - Palindrome Check in Python (Without Built-in Functions)
word = "google"
reversed_word = word[::-1]

if word == reversed_word:
    print(f"'{word}' is a palindrome")
else:
    print(f"'{word}' is not a palindrome")
