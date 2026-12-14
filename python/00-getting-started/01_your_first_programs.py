"""
GETTING STARTED 1: your first programs

Run it:   python3 01_your_first_programs.py        (Windows: py 01_your_first_programs.py)

HOW TO USE THIS FILE
Read from the top. Any line starting with # is a COMMENT: a note for humans that Python ignores.
Run the file, match each line of OUTPUT to the code that made it, then change something and run it
again. Read, run, change, run: that loop is how everyone learns to program.
"""

# ---- 1. print: make the computer show something -----------------------------------------
print("Hello, world!")
print("Python is", "fun")  # things separated by commas are printed with a space between them
print(2 + 3)  # print can show the result of a calculation
# TRY IT: change "world" to your own name and run the file again.

# ---- 2. variables: a name that remembers a value ----------------------------------------
name = "Asha"
age = 17
print(name, "is", age, "years old")
age = age + 1  # read this as: new age = old age + 1. Variables can change.
print("Next year", name, "will be", age)
print(f"{name} is {age} years old")  # an f-string puts variables inside text (note the f)
# TRY IT: make a variable called city and print a sentence that uses it.

# ---- 3. numbers --------------------------------------------------------------------------
price = 4.5
quantity = 3
total = price * quantity
print("Total cost:", total)
print("7 / 2  =", 7 / 2)  # 3.5  normal division
print("7 // 2 =", 7 // 2)  # 3    whole-number division (drops the remainder)
print("7 % 2  =", 7 % 2)  # 1    the remainder, called "modulo"
print("2 ** 3 =", 2 ** 3)  # 8    two to the power of three
# TRY IT: how many full weeks are in 100 days? (use // and %)

# ---- 4. text -----------------------------------------------------------------------------
word = "Python"
print(word.upper(), word.lower(), len(word))  # PYTHON python 6
print(word[0], word[-1], word[0:3])  # P n Pyt   counting starts at 0, not 1!
print("Py" in word)  # True
# TRY IT: print the last three letters of word.

# ---- 5. decisions: if / elif / else ------------------------------------------------------
if age >= 18:
    print(name, "is an adult")
else:
    print(name, "is not an adult yet")

score = 72
if score >= 90:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"
print("A score of", score, "is grade", grade)
# TRY IT: change score to 95, then to 40, and predict the grade before you run.

# ---- 6. repetition: for and while loops --------------------------------------------------
for number in range(1, 6):  # 1, 2, 3, 4, 5  (the last number is NOT included)
    print(number, "squared is", number * number)

countdown = 3
while countdown > 0:  # keep going while this is true
    print(countdown)
    countdown = countdown - 1
print("Liftoff!")
# TRY IT: print the 7 times table (7 x 1 up to 7 x 10).

# ---- 7. lists: many values in one variable -----------------------------------------------
fruits = ["apple", "banana", "cherry"]
fruits.append("mango")
print(fruits, "has", len(fruits), "items")
for fruit in fruits:
    print("I like", fruit)
print(fruits[0], fruits[-1])  # apple mango
# TRY IT: add your favourite fruit and print the list in alphabetical order (sorted(fruits)).

# ---- 8. functions: a named recipe you can reuse ------------------------------------------
def greet(person):
    return "Hello, " + person + "!"


def area_of_rectangle(width, height):
    return width * height


print(greet("Ben"))
print("Area:", area_of_rectangle(4, 5))


def split_bill(bill, people, tip_percent=10):
    total_with_tip = bill + bill * tip_percent / 100
    return round(total_with_tip / people, 2)


print("Each person pays:", split_bill(120, 4))  # 120 + 12 tip = 132, shared by 4 = 33.0
# TRY IT: write a function celsius_to_fahrenheit(c). The formula is c * 9 / 5 + 32.

# ---- 9. asking the user (input) ----------------------------------------------------------
# input() pauses and waits for you to type. It is left commented out so this file can run on its
# own. Delete the two # signs on the next two lines to try it:
# typed = input("What is your name? ")
# print("Nice to meet you,", typed)

# ---- the checks: this file tests itself --------------------------------------------------
assert total == 13.5
assert age == 18 and grade == "B"
assert fruits == ["apple", "banana", "cherry", "mango"]
assert greet("Ben") == "Hello, Ben!" and area_of_rectangle(4, 5) == 20
assert split_bill(120, 4) == 33.0
assert split_bill(100, 3, tip_percent=0) == 33.33

# NEXT: lesson 2 teaches you to read the error messages you are about to meet.
print("\nAll checks passed. OK")
