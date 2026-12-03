# Q012: Write a program to find the first and last occurrence of a character using string methods.
text = input("Enter a string: ")
char = input("Enter the character to search: ")
first = text.find(char)
last = text.rfind(char)
if first != -1:
    print(f"First occurrence index: {first}")
    print(f"Last occurrence index: {last}")
else:
    print(f"'{char}' not found in the string.")
