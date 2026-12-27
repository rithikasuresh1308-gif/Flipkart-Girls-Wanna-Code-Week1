text = input("Enter a sentence: ").lower()

count = 0

for ch in text:
    if ch in "aeiou":
        count = count + 1

print("Number of vowels:", count)