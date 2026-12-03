# Q030: Write a program to count the number of even and odd elements in a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_count = sum(1 for n in numbers if n % 2 == 0)
odd_count = len(numbers) - even_count
print("Even count:", even_count)
print("Odd count:", odd_count)
