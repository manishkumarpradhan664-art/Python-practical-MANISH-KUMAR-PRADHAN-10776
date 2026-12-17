# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 1 | Question: 1.2
"""Text Forensics & Password Policy Auditor."""

import re
import string

paragraph = input("Enter a multi-word paragraph: ").strip()
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
counts = {
    "uppercase": sum(ch.isupper() for ch in paragraph),
    "lowercase": sum(ch.islower() for ch in paragraph),
    "digits": sum(ch.isdigit() for ch in paragraph),
    "special symbols": sum(ch in string.punctuation for ch in paragraph),
    "spaces": sum(ch.isspace() for ch in paragraph),
}
palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
for label, count in counts.items():
    print(f"{label.title()}: {count}")
print("Palindrome words:", palindromes or "None")
print("Reversed words:", reversed_words)
print("Masked preview:", paragraph[:3] + "*" * max(0, len(paragraph) - 6) + paragraph[-3:] if len(paragraph) > 6 else "*" * len(paragraph))

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password),
]
print("\n--- PASSWORD POLICY ---")
labels = ["At least 10 characters", "Mixed uppercase and lowercase", "Contains a digit",
          "Contains a symbol", "Contains no spaces"]
for label, passed in zip(labels, rules):
    print(f"{'PASS' if passed else 'FAIL'}: {label}")
score = sum(rules)
print(f"Strength score: {score}/5")
print("Strength:", "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak")
