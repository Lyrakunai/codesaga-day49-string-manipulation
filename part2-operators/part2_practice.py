# ===============================================
# Topic: String Operators & Membership Operators
# ===============================================


# ----------------------------
# 1. Concatenation (+)
# ----------------------------
first_name = "Nainu"
last_name = "Kumari"

print(first_name + " " + last_name)

city = "Patna"
state = "Bihar"

print(city + ", " + state)

print("Welcome " + first_name)



# ----------------------------
# 2. Replication (*)
# ----------------------------
print("=" * 20)

print("Hi " * 3)

print("*" * 10)



# ----------------------------
# 3. Membership Operator (in)
# ----------------------------
text = "Python"

print("Py" in text)
print("thon" in text)
print("Java" in text)

sentence = "I love Python"

print("Python" in sentence)
print("love Python" in sentence)



# ----------------------------
# 4. Membership Operator (not in)
# ----------------------------
print("Java" not in text)
print("Py" not in text)

password = "abc123"

print("@" not in password)



# ----------------------------
# 5. Case Sensitivity
# ----------------------------
print("python" in text)
print("P" in text)
print("p" in text)