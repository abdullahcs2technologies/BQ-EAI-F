# ============================================
# 🐍 Python Basics: Variables & Data Types
# ============================================

# ============================================
# 📦 What is a Variable?
# ============================================
# A variable is like a labeled box where you store data.
# You give it a name, put a value inside, and use it later.
#
# Syntax: variable_name = value
#
# - The `=` sign is the ASSIGNMENT operator (not "equals").
# - It assigns the value on the RIGHT to the variable on the LEFT.
# - Variable names should be descriptive and follow these rules:
#   ✅ Use letters, numbers, underscores (_)
#   ✅ Must start with a letter or underscore
#   ❌ Cannot start with a number
#   ❌ No spaces or special characters (!@#$%^&*)
#   ❌ Cannot use Python reserved words (if, for, while, etc.)

# ============================================
# 🧱 Creating Variables
# ============================================

# String (text) — wrapped in quotes
name = "Abdullah"
language = "Python"

# Integer (whole number) — no quotes needed
age = 22
year = 2026

# Float (decimal number)
gpa = 3.85

# Boolean (True or False) — capital T and F
is_student = True

# ============================================
# 🖨️  Printing Variables
# ============================================
# You can print a variable directly or use text with it.

# Print a single variable
print(name)

# Print multiple values separated by a space
print("My name is", name)

# f-strings (Formatted Strings) — The BEST way! 🌟
# Put an 'f' before the quote, then wrap variables in {}
print(f"Hello! I'm {name}")
print(f"I study {language} and I'm {age} years old")
print(f"My GPA is {gpa}")
print(f"Am I a student? {is_student}")

# ============================================
# 🔄 Changing Variable Values
# ============================================
# Variables can be changed at any time — just reassign them!

score = 100
print(f"Original score: {score}")

score = 95  # Updated!
print(f"Updated score: {score}")

# ============================================
# 📚 Data Types in Python
# ============================================
# Every value has a TYPE. Use `type()` to check it.

print(type(name))       # <class 'str'>   — String
print(type(age))        # <class 'int'>   — Integer
print(type(gpa))        # <class 'float'> — Float
print(type(is_student)) # <class 'bool'>  — Boolean

# ============================================
# 🎯 Quick Summary
# ============================================
# | Type      | Example          | Description              |
# |-----------|------------------|--------------------------|
# | str       | "Hello"          | Text                     |
# | int       | 42               | Whole numbers            |
# | float     | 3.14             | Decimal numbers          |
# | bool      | True / False     | True or False values     |
#
# ============================================
# 🚀 Try It Yourself!
# ============================================
# 1. Create your own variables (favorite color, pet name, etc.)
# 2. Print them using f-strings
# 3. Change a value and print it again!
# ============================================
