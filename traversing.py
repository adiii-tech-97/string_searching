text = "Python"

# 1.
for ch in text:
    print(ch)

# 2.
i = 0
while i < len(text):
    print(text[i])
    i += 1

#3.
text = "Python Programming"
vowels = "aeiouAEIOU"
count = 0

for ch in text:
    if ch in vowels:
        count += 1

print("Vowels:", count)

#4.
count = 0

for ch in text:
    if ch.isalpha() and ch not in vowels:
        count += 1

print("Consonants:", count)

# 5.
for i in range(len(text)):
    print(i, text[i])