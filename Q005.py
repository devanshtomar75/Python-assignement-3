# Q005: Write a program to check whether a given string is a palindrome.
text = input("Enter a string: ")
cleaned = text.lower()
if cleaned == cleaned[::-1]:
    print(f"'{text}' is a Palindrome.")
else:
    print(f"'{text}' is NOT a Palindrome.")
