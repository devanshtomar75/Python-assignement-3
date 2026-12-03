# Q013: Write a program to check whether a given string starts and ends with a particular character.
text = input("Enter a string: ")
char = input("Enter the character to check: ")
print(f"Starts with '{char}':", text.startswith(char))
print(f"Ends with '{char}':", text.endswith(char))
