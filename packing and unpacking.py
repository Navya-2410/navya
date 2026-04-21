def aiml(n):
    if n.isdigit():
        return int(n)
    else:
        return n
a=[aiml(n) for n in input().split()]
b=tuple(a)
print(f"Packed arguments:{b}")
for crt in b:
    print(f"Unpacked:{crt}")
