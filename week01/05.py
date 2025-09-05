"""
x, y - 나
w, h - 직
a = 직-나(x)
b = 나-0(x)
c = 직-나(y)
d = 나-0(y)
"""
x, y, w, h = map(int, input().split())
print(min(w-x, x-0, h-y, y-0))