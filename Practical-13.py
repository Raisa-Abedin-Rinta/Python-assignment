import re

print("Email:", bool(re.fullmatch(r"\S+@\S+\.\w+", "raisaabedin@gmail.com")))
print("Phone:", bool(re.fullmatch(r"01\d{9}", "01312077717")))
