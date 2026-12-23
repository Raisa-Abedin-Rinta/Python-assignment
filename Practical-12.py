import re

text = "My roll is 6525 and my marks are 85"
print("Numbers:", re.findall(r"\d+", text))
print("Found roll:", bool(re.search("roll", text)))
