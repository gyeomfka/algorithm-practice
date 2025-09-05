a, b = map(int, input().split())

a = str(a)
b = str(b)

r_a = ""
r_b = ""

for i in a:
    r_a = i + r_a

for i in b:
    r_b = i + r_b

print(max(r_a, r_b))

# for i in a:
#     reversed_a = i + reversed_a

# print(int(reversed_a))

