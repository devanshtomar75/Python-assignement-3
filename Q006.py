# Q006: Write a program to count uppercase and lowercase characters in a string.
text = input("Enter a string: ")
upper_count = sum(1 for ch in text if ch.isupper())
lower_count = sum(1 for ch in text if ch.islower())
print("Uppercase characters:", upper_count)
print("Lowercase characters:", lower_count)
