# Q037: Write a program to find the second-largest element in a list.
numbers = [10, 45, 23, 89, 67, 89]
unique_nums = sorted(set(numbers))
if len(unique_nums) >= 2:
    print("Second-largest element:", unique_nums[-2])
else:
    print("List does not have a second-largest element.")
