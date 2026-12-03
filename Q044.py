# Q044: Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
original = [1, 2, 3]
direct_ref = original
shallow_copy = original.copy()

original.append(4)
print("Original:", original)
print("Direct assignment (affected):", direct_ref)
print("Using copy() (unaffected):", shallow_copy)
