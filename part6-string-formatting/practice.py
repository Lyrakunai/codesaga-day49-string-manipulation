# ============================
# Codesaga Day 49 - Practice
# Topic: String Formatting
# ============================

# ---------- Variables ----------

name = "Nainu"
age = 18
marks = 65

# ---------- f-Strings ----------

print(f"Hello {name}")
print(f"My name is {name} and I am {age} years old.")
print(f"Marks = {marks}")

# ---------- Expressions ----------

a = 15
b = 25

print(f"{a + b}")
print(f"{a * b}")
print(f"{len(name)}")
print(f"{name.upper()}")

# ---------- Tuple Representation ----------

print(f"{a, b}")

# ---------- List Representation ----------

numbers = [10, 20, 30]
print(f"{numbers}")

# ---------- Dictionary Representation ----------

student = {
    "name": "Nainu",
    "age": 18
}

print(f"{student}")

# ---------- Conditional Expression ----------

print(f"{'Pass' if marks >= 33 else 'Fail'}")

# ---------- .format() ----------

print("Hello {}".format(name))
print("{} is {} years old.".format(name, age))
print("{1} {0}".format(age, name))
print("Hello {n}".format(n=name))

# ---------- % Formatting ----------

print("Hello %s" % name)
print("Age = %d" % age)
print("%s %d" % (name, age))
