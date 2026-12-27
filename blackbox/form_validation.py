import re

def validate_form(name, age, email):
    if not name or not name.isalpha():
        return "Invalid name"
    if not (18 <= age <= 60):
        return "Invalid age"
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return "Invalid email"
    return "Valid"
