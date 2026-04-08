import re

text="Python 123"

print(re.findall("[0-9]",text))
print(re.findall("[A-Za-z]",text))