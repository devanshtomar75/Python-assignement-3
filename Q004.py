# Q004: Write a program to reverse a string without using built-in reverse functions.
text = input("Enter a string: ")
reversed_str = ""
for ch in text:
    reversed_str = ch + reversed_str
print("Reversed string:", reversed_str)
