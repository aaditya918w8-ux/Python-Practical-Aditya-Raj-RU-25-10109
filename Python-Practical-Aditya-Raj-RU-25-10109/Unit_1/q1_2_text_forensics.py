# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
import string


def mask_sensitive(word):
    """Mask emails (keep 2 chars of user + domain) and 10-digit phone numbers."""
    clean = word.strip(".,;!?")
    if "@" in clean and "." in clean:
        user, domain = clean.split("@", 1)
        return user[:2] + "*" * (len(user) - 2) + "@" + domain
    if clean.isdigit() and len(clean) == 10:
        return "*" * 6 + clean[-4:]
    return word


def text_report(text):
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digits = sum(1 for c in text if c.isdigit())
    spaces = text.count(" ")
    special = sum(1 for c in text if c in string.punctuation)

    print("\n--- TEXT REPORT ---")
    print(f"Words: {len(words)} | Sentences: {len(sentences)}")
    print(f"Uppercase: {upper} | Lowercase: {lower} | Digits: {digits} | "
          f"Special: {special} | Spaces: {spaces}")

    cleaned = [w.strip(string.punctuation).lower() for w in words]
    pals = sorted({w for w in cleaned if len(w) > 1 and w == w[::-1]})
    print("Palindrome words:", pals if pals else "None")
    print("Reversed words  :", " ".join(w[::-1] for w in words))
    print("Reversed order  :", " ".join(words[::-1]))
    print("Masked preview  :", " ".join(mask_sensitive(w) for w in words))


def password_audit(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Has upper & lower case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Has a digit": any(c.isdigit() for c in pwd),
        "Has a symbol": any(c in string.punctuation for c in pwd),
        "No spaces": " " not in pwd,
    }
    score = 0
    print("\n--- PASSWORD AUDIT ---")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
        score += ok
    label = {5: "Very Strong", 4: "Strong", 3: "Moderate"}.get(score, "Weak")
    print(f"Strength score: {score}/5 ({label})")


def main():
    text = input("Enter a paragraph: ")
    pwd = input("Enter a candidate password: ")
    text_report(text)
    password_audit(pwd)


if __name__ == "__main__":
    main()
