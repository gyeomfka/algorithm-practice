# a * i = a*i
# a = map(int, input().split())
a, b = map(int, input().split())
num_arr = [int(x) for x in input().split()]

for i in range(a):
    if num_arr[i] < b:
        print(num_arr[i])

# short coding
a, b = map(int, input().split())
num_arr = list(map(int, input().split()))

for v in num_arr[:a]:
    if v < b: print(v)