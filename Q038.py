# Q038: Write a program to remove duplicate elements from a list.
numbers = [1, 2, 2, 3, 4, 4, 5, 1]
unique_list = list(dict.fromkeys(numbers))
print("Original list:", numbers)
print("Without duplicates:", unique_list)
