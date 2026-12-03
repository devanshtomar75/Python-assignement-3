# Q003: Write a program to count vowels and consonants separately in a string.
text = input("Enter a string: ")
vowels = consonants = 0
for ch in text:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("Vowels:", vowels)
print("Consonants:", consonants)
