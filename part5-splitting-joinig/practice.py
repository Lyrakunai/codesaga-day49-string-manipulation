# ==============================
# Codesaga Day 50 Practice
# Topics: split(), join(), replace()
# ==============================

# ---------- split() ----------

text = "I Love Python"
print(text.split())

fruits = "Apple###Mango###Banana"
print(fruits.split("###"))

data = "A B C D"
print(data.split(" ", 2))

csv = "Rahul,Aman,Priya"
print(csv.split(","))


# ---------- join() ----------

letters = ["P", "Y", "T", "H", "O", "N"]
print("-".join(letters))

names = ["Rahul", "Aman", "Priya"]
print(" | ".join(names))

print("*".join("Python"))


# ---------- replace() ----------

text = "I love Java"
print(text.replace("Java", "Python"))

text = "banana"
print(text.replace("a", "@"))

text = "cat cat cat"
print(text.replace("cat", "dog", 2))

text = "Python"
print(text.replace("Java", "C"))

text = "Python"
print(text.replace("python", "Java"))


# ---------- Multiple Replacements ----------

text = "I like Java"
print(text.replace("Java", "Python").replace("like", "love"))


# ---------- Store Returned String ----------

text = "Hello Python"
text = text.replace("Python", "World")
print(text)
