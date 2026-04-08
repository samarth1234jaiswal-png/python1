text = input("Enter a string: ")

print(text.lower())
print(text.upper())
print(text.title())
print(text.swapcase())
print(text.capitalize())
print(text.islower())
print(text.isupper())

print(text.replace("a","@"))
print(text.strip())
print(text.find("a"))

words = text.split()
print(words)

joined = "-".join(words)
print(joined)

print(text.casefold())
print("Formatted: {}".format(text))