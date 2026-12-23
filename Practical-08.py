def count(n):
    for i in range(1, n + 1):
        yield i

for value in count(5):
    print(value)
