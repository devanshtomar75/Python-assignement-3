# Q018: Write a program to find the longest word in a given sentence using string operations.
sentence = input("Enter a sentence: ")
words = sentence.split()
if words:
    longest = max(words, key=len)
    print(f"Longest word: '{longest}' (length {len(longest)})")
else:
    print("No words entered.")
