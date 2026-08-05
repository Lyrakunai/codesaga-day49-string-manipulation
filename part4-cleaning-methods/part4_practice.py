# ==========================================
# Codesaga - Day XX
# Topic: Cleaning Methods
# ==========================================


# Escape Characters
print("Hello\nWorld")
print("Python\tProgramming")
print("C:\\Users\\Nainu")
print("He said \"Hello\"")
print('It\'s Python')

print("-" * 30)


# strip()
text = "   Python   "
print(text.strip())

print("-" * 30)


# lstrip()
text = "   Codesaga"
print(text.lstrip())

print("-" * 30)


# rstrip()
text = "Codesaga   "
print(text.rstrip())

print("-" * 30)


# strip with characters
text = "###Python###"
print(text.strip("#"))

text = "***Welcome***"
print(text.strip("*"))

text = "***###Python###***"
print(text.strip("*#"))

print("-" * 30)


# Mixed Cleaning
text = "   ###Codesaga###   "
print(text.strip().strip("#"))

print("-" * 30)


# Character Mode
text = "xxxPythonxxxx"
print(text.lstrip("x"))
print(text.rstrip("x"))
print(text.strip("x"))
print("-" * 30)


# Character + Whitespace
text = "xxx Python xxx"
print(text.strip("x").strip())

print("-" * 30)


# Real World Example 1
username = "   Nainu   "
print(username.strip())



# Real World Example 2
employee_id = "      EMP1001"
print(employee_id.lstrip())


# Real World Example 3
product_code = "ABX-2045      "
print(product_code.rstrip())

print("-" * 30)


# Cleaning Multiple Data
names = [
    " Aman",
    "Priya ",
    " Ravi ",
    "Neha"
]

for name in names:
    print(name.strip())