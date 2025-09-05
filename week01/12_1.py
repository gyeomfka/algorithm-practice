result = []

for i in range(int(input())):
    total_point = 0
    student_count = int(input())
    average_point = 0
    upper_average_count = 0

    num_arr = [int(x) for x in input().split()]

    for i in num_arr:
        total_point += i

    average_point = total_point // student_count

    for i in num_arr:
        if i > average_point:
            upper_average_count += 1

    result.append(round((upper_average_count / student_count) * 100, 3))
    # print(f"{round((upper_average_count / student_count) * 100, 3):.3f}%")

for i in result:
    print(f"{i:.3f}%")