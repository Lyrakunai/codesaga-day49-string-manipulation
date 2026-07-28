# ==========================================
# Codesaga - Day 49
# String Revision Practice
# ==========================================


# ------------------------------------------
# 1. String Immutability
# ------------------------------------------
text = "python"

print(text)
print(text.upper())
print(text)



# ------------------------------------------
# 2. Indexing
# ------------------------------------------
word = "Codesaga"

print(word[0])
print(word[-1])



# ------------------------------------------
# 3. Slicing
# ------------------------------------------
word = "Codesaga"
print(word[:4])
print(word[4:])
print(word[::-1])



# ------------------------------------------
# 4. String Operators
# ------------------------------------------
word = "Codesaga"
print("Code" + "Saga")
print("Hi " * 3)



# ------------------------------------------
# 5. Membership
# ------------------------------------------
word = "Codesaga"
print("Saga" in word)
print("Java" in word)
print("saga" not in word)
print("java" not in word)



# ------------------------------------------
# 6. Searching Methods
# ------------------------------------------
sentence = "Python Programming"

print(sentence.find("Pro"))
print(sentence.index("P"))
print(sentence.count("m"))



# ------------------------------------------
# 7. Case Methods
# ------------------------------------------
name = "nAiNu kuMaRi"

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.swapcase())



# ------------------------------------------
# 8. Checking Methods
# ------------------------------------------
print("Python".isalpha())
print("Python123".isalnum())
print("12345".isdigit())
print("HELLO".isupper())
print("hello".islower())
print("Python Programming".istitle())



# ------------------------------------------
# 9. Cleaning Methods
# ------------------------------------------
dirty = "   Hello Python   "

print(dirty.strip())
print(dirty.lstrip())
print(dirty.rstrip())



# ------------------------------------------
# 10. Replace
# ------------------------------------------
print("I like Java".replace("Java", "Python"))



# ------------------------------------------
# 11. Split & Join
# ------------------------------------------
data = "   nAiNu    KumAri   "

words = data.split()
clean_name = " ".join(words)

print(words)
print(clean_name)



# ------------------------------------------
# 12. Formatting
# ------------------------------------------
language = "Python"
version = 3.14

print(f"{language} {version}")
print("{} {}".format(language, version))
print("%s %.2f" % (language, version))



# ------------------------------------------
# 13. Method Chaining
# ------------------------------------------
messy = "   pYtHoN    prOgRaMmInG   "

result = " ".join(messy.split()).title()

print(result)