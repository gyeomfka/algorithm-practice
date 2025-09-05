num_arr = []

for i in range(9):
    num_arr.append(int(input()))

max_num = 0
max_index = 0

for i in range(len(num_arr)):
    if num_arr[i] > max_num:
        max_num = num_arr[i]
        max_index = i+1

print(max_num)
print(max_index)