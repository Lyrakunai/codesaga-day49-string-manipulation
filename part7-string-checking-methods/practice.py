# Codesaga - String Checking Methods

# Character Checking Methods

text = "Python"
print(text.isalpha())

text = "12345"
print(text.isdigit())

text = "Python123"
print(text.isalnum())


# Case Checking Methods

text = "python123"
print(text.islower())

text = "PYTHON123"
print(text.isupper())


# Whitespace Checking

text = "   "
print(text.isspace())


# Boundary Checking Methods

text = "Python Programming"
print(text.startswith("Python"))
print(text.endswith("Programming"))


# Case Sensitivity

text = "Python"
print(text.startswith("python"))
print(text.endswith("PYTHON"))


# Real-Life Validation

student_id = "STU1025"
print(student_id.startswith("STU"))

filename = "report.pdf"
print(filename.endswith(".pdf"))

username = "Rahul123"
print(username.isalnum())
