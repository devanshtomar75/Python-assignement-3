# Q049: Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
t = (10, 20, 30)
print("Original tuple:", t)

# Attempting t[0] = 99 raises TypeError because tuples are immutable.
modified_t = (99,) + t[1:]
print("Modified tuple via concatenation:", modified_t)
