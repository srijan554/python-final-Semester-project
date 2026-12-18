# Unit 1 - Question 1.2: Text Forensics and Password Auditor
text = input("Enter a paragraph: ")
password = input("Enter a password: ")

words = text.split()
print("\nWord count:", len(words))
print("Sentence count:", len([s for s in text.split(".") if s.strip()]))
print("Uppercase letters:", sum(c.isupper() for c in text))
print("Lowercase letters:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", sum(c.isspace() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))

clean_words = [w.strip(".,!?") for w in words]
print("Palindrome words:", [w for w in clean_words if len(w) > 1 and w.lower() == w.lower()[::-1]])
print("Reversed words:", [w[::-1] for w in words])
print("Masked preview:", " ".join(w[0] + "*" * (len(w)-1) for w in words if w))

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\nPassword rules:")
for name, result in zip(
    ["Length >= 10", "Mixed case", "Has digit", "Has symbol", "No spaces"], rules
):
    print(name, ":", "Pass" if result else "Fail")
print("Password strength:", sum(rules), "/ 5")
