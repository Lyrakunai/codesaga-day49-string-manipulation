# ========================================
# Day 50 - String Searching & Case Methods
# ========================================



# --------------------------
# find()
# --------------------------
text = "Python Programming"
print(text.find("Python"))
print(text.find("Java"))



# --------------------------
# index()
# --------------------------
text = "Python Programming"
print(text.index("Programming"))



# --------------------------
# count()
# --------------------------
text = "banana"
print(text.count("a"))
print(text.count("na"))



# --------------------------
# startswith()
# --------------------------
text = "Python Programming"
print(text.startswith("Python"))
print(text.startswith("Py"))
print(text.startswith("Programming"))


# --------------------------
# Secure Website
# --------------------------
url = "https://www.google.com"

if url.startswith("https://"):
    print("Secure Website")
else:
    print("Not Secure")


# --------------------------
# Employee ID
# --------------------------
employee_id = "EMP-2048"

if employee_id.startswith("EMP-"):
    print("Valid Employee ID")
else:
    print("Invalid Employee ID")


# --------------------------
# Cheking Department
# --------------------------
roll = "CS2026-105"

if roll.startswith("CS"):
    print("Computer Science Student")
else:
    print("Other Department")



# --------------------------
# endswith()
# --------------------------
file = "notes.pdf"
print(file.endswith(".pdf"))


# --------------------------
# Image file chek
# --------------------------
filename = "birthday_photo.png"

if filename.endswith(".png") or filename.endswith(".jpg"):
    print("Image File")
else:
    print("Other File")


# --------------------------
# Email ID
# --------------------------
email = "student@gmail.com"

if email.find("@") != -1 and email.endswith(".com"):
    print("Valid Email")
else:
    print("Invalid Email")



# --------------------------
# Case Methods
# --------------------------

name = "python programming"

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())

secret = "PyThOn Is FuN"
print(secret.swapcase())



# --------------------------
# Combined Practice
# --------------------------

# username
username = "codesaga_user"

if username.startswith("code") and username.find("_") != -1:
    print("Valid Username")
else:
    print("Invalid Username")



# finding
course = "Python Programming"

if course.startswith("Python"):
    print("Python Course")

print(course.find("Programming"))



# product code
code = "PRD-Phone-2026"

print(code.count("Phone"))

if code.startswith("PRD-"):
    print("Valid Product Code")



# file finding
document = "project_report.pdf"

if document.find(".pdf") != -1:
    print("PDF Found")
else:
    print("PDF Not Found")