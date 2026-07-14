text = "Python,Java,C++,Go"

# 1.
languages = text.split(",")
print(languages)

# 2.
print(" | ".join(languages))

# 3.
print(text.replace("Java", "Rust"))

# 4.
text = "Python Python Python"
print(text.replace("Python", "Java", 1))