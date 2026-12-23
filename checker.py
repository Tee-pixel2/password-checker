password = input("Enter a password: ")
length=len(password)

if length >= 12:
    print("Length: good")
elif length >= 8:
    print("Length: okay, but 12+ is safer")
else:
    print("Length: too short")

has_upper = any(ch.isupper() for ch in password)
has_lower = any(ch.islower() for ch in password)
has_digit = any(ch.isdigit() for ch in password) 
has_symbol = any(not ch.isalnum() for ch in password) 

if not has_upper:
    print("Add an uppercase letter") 
if not has_lower: 
    print("Add lowercase letter") 
if not has_digit:
    print("Add a number")
if not has_symbol:
    print("Add a symbol like ! or #")

common = ["password", "123456", "qwerty",
"password123", "iloveyou", "admin", "letmein"]

score = 0
if length >= 12:
    score += 2
elif length >= 8: 
    score += 1
score += has_upper + has_lower +has_digit + has_symbol

print("score:", score, "out of 6") 

if password.lower() in common: 
    print("Rating: Weak, this is a common password")
elif score >= 5:
    print("Rating: Strong")
elif score >= 3: 
    print("Rating: Medium")
else: 
    print("Rating: Weak")