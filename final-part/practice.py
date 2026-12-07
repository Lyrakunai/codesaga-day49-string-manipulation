# ==========================================
# Codesaga Day 49 (Final Part)
# Practice File
# ==========================================


# ------------------------------------------
# 1. String Checking Methods
# ------------------------------------------

print("Python".isalpha())
print("123".isdigit())
print("abc123".isalnum())
print("python".islower())
print("HELLO".isupper())
print("   ".isspace())


# ------------------------------------------
# 2. String Comparison
# ------------------------------------------

print("apple" == "apple")
print("cat" != "dog")
print("A" < "a")
print("cat" > "car")
print("abc" < "abcd")
print("10" < "100")
print("100" > "10")
print("20" > "2")


# ------------------------------------------
# 3. Unicode Practice
# ------------------------------------------

print(ord("A"))
print(ord("a"))
print(ord("1"))

print(chr(65))
print(chr(97))


# ------------------------------------------
# 4. String Iteration
# ------------------------------------------

text = "Python"

for ch in text:
    print(ch)

print()

for i in range(len(text)):
    print(i, text[i])


# ------------------------------------------
# 5. Reverse String
# ------------------------------------------

text = input("Enter text: ")

reverse = ""

for ch in text:
    reverse = ch + reverse

print("Reverse:", reverse)


# ------------------------------------------
# 6. Palindrome
# ------------------------------------------

text = input("Enter word: ")

reverse = ""

for ch in text:
    reverse = ch + reverse

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# ------------------------------------------
# 7. Count Vowels
# ------------------------------------------

text = input("Enter text: ")

count = 0

for ch in text:
    if ch in "aeiouAEIOU":
        count += 1

print("Vowels:", count)


# ------------------------------------------
# 8. Count Digits
# ------------------------------------------

text = input("Enter text: ")

count = 0

for ch in text:
    if ch.isdigit():
        count += 1

print("Digits:", count)


# ------------------------------------------
# 9. Count Spaces
# ------------------------------------------

text = input("Enter text: ")

count = 0

for ch in text:
    if ch == " ":
        count += 1

print("Spaces:", count)


# ------------------------------------------
# 10. Character Frequency
# ------------------------------------------

text = input("Enter text: ")
target = input("Enter character: ")

count = 0

for ch in text:
    if ch == target:
        count += 1

print("Frequency:", count)


# ------------------------------------------
# 11. Search Character
# ------------------------------------------

text = input("Enter text: ")
target = input("Enter character: ")

if target in text:
    print("Found")
else:
    print("Not Found")


# ------------------------------------------
# 12. Remove Spaces
# ------------------------------------------

text = input("Enter text: ")

result = ""

for ch in text:
    if ch != " ":
        result += ch

print(result)


# ------------------------------------------
# 13. Replace Logic
# ------------------------------------------

text = input("Enter text: ")

result = ""

for ch in text:
    if ch == "a":
        result += "@"
    else:
        result += ch

print(result)
