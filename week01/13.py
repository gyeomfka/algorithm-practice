a = int(input())
b = int(input())
c = int(input())

condition_arr = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
mission_number = a * b * c

for digit in str(mission_number):
    condition_arr[int(digit)] += 1
    
print("\n".join(map(str, condition_arr)))