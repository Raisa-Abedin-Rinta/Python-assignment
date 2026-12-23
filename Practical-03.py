with open("data.txt", "w") as f:
    f.write("Python Programming\n")

with open("data.txt", "a") as f:
    f.write("File Handling")

print(open("data.txt").read())
