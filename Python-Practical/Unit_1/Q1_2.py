# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = len(re.findall(r"[.!?]+", paragraph))
upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

clean_words = [re.sub(r"[^A-Za-z0-9]", "", word) for word in words]
palindromes = [word for word in clean_words
               if len(word) > 1 and word.lower() == word.lower()[::-1]]
reversed_words = [word[::-1] for word in words]

masked = re.sub(r"[\w.-]+@[\w.-]+\.\w+", "*****@*****.com", paragraph)
masked = re.sub(r"\b\d{10}\b", "******" + "****", masked)

rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    not any(ch.isspace() for ch in password)
]

print("\n----- TEXT FORENSICS REPORT -----")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Uppercase:", upper, "| Lowercase:", lower)
print("Digits:", digits, "| Special symbols:", special, "| Spaces:", spaces)
print("Palindrome words:", palindromes)
print("Reversed words:", reversed_words)
print("Masked preview:", masked)

print("\n----- PASSWORD SECURITY REPORT -----")
labels = ["Length >= 10", "Mixed uppercase/lowercase", "Contains digit",
          "Contains symbol", "No spaces"]
for label, passed in zip(labels, rules):
    print(label + ":", "PASS" if passed else "FAIL")
print("Password strength:", sum(rules), "/ 5")
