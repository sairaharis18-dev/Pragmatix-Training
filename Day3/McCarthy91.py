def new(n):
    if n>100:
        return n-10
    return new(new(n+11))
print(new(120))