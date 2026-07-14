text = "   Python Programming   "

print(text.lstrip())
print(text.rstrip())
print(text.strip())

clean = text.strip()

print("Original Length:", len(text))
print("Clean Length:", len(clean))