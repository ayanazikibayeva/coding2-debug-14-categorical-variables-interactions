"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "9eaae51328c365a798e47d5dd2128ee1"
GRADE_HASH = "5615a232538a59de57eea7c4a78a2ad71bc59b334d8232421eb197af47090cbc"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
