for i in range(int(input())):
    class_points = [int(x) for x in input().split()]

    total_point = 0
    student_count = class_points[0]
    average_point = 0
    upper_average_count = 0

    num_arr = class_points[1:]

    for i in num_arr:
        total_point += i

    average_point = total_point // student_count

    for i in num_arr:
        if i > average_point:
            upper_average_count += 1

    print(f"{round((upper_average_count / student_count) * 100, 3):.3f}%")
