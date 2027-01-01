# Exercise 1

user_name = input("Enter your name: ")
print(user_name)
print(len(user_name))

if len(user_name):
    print(user_name[0])
    print(user_name[-1])
print(user_name.lower())
print(user_name.upper())
print(user_name[::-1])


# Exercise 2

user_input = input("Enter your name: ")

user_input = user_input.strip()

user_input = user_input.title()

print(user_input)

if not len(user_input):
    print("Name cannot be empty")


# Exercise 3

user_email = input("Enter your email id: ")

user_email = user_email.strip()
user_email = user_email.lower()

if not len(user_email):
    print("Invalid email")

elif  "@" not in user_email:
    print("Invalid email")

elif "." not in user_email:
    print("Invalid email")

elif user_email[0] == "@":
    print("Invalid email")

elif " " in user_email:
    print("Invalid email")

else:
    print("Valid email")

# Exercise 4

sentence = "Python is easy and Python is powerful"

print(sentence.lower())
print(sentence.count("Python"))

if sentence.find('Java') == -1:
    print("Java not found")
else:
    print("Java found")
list_word = sentence.split(" ")
print(list_word)
print(len(list_word))
print(list_word[0],list_word[-1])


# Exercise 5
password = input("Enter your password: ")
incorrect_password = True

while incorrect_password:

    password_length = len(password)

    digit_count = 0
    uppercase_count = 0
    lowercase_count = 0
    space_count = 0

    for char in password:
        if char.isdigit():
            digit_count += 1
        elif char.islower():
            lowercase_count += 1
        elif char.isupper():
            uppercase_count += 1
        elif char.isspace():
            space_count += 1
        else:
            continue

    error_count = 0

    if password_length < 8:
        print("Minimum length must be 8 characters")
        error_count +=1
    if digit_count < 1:
        print("Password must contain atleast one digit.")
        error_count += 1

    if lowercase_count < 1:
        print("Password must contain atleast one lowercase letter.")
        error_count += 1

    if uppercase_count < 1:
        print("Password must contain atleast one uppercase letter.")
        error_count += 1

    if space_count > 0:
        print("Password must not contain space in it.")
        error_count += 1

    if error_count > 0:
        password = input("Enter correct password: ")
    else:
        print("Strong password")
        incorrect_password = False

# Exercise 5

def clean_text(text):

    text = text.strip().lower()
    return text

def count_words(text):

    text_list = text.split()
    return len(text_list)

def count_characters(text):

    text = text.strip()
    return len(text) - text.count(" ")

def count_vowels(text):

    vowel_list = ['a','e','i','o','u']
    text = text.lower()
    vowel_count = 0

    for char in text:
        if char in vowel_list:
            vowel_count += 1

    return vowel_count

def reverse_text(text):

    return text[::-1]

def find_word(text,word):

    word  = word.lower()
    text = text.lower()
    text_list = text.split()
    if word in text_list:
        return "Word found!"
    return "Not found"


text = input("Enter the text: ")

print(f"Cleaned text: {clean_text(text)}")
print(f"Total words: {count_words(text)}")
print(f"Charaxters without spaces: {count_characters(text)}")
print(f"Vowels: {count_vowels(text)}")
print(f"Reversed text: {reverse_text(text)}")
print(find_word(text, input("Search word: ")))



    