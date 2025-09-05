count = int(input())

for i in range(count):
    ox_str = input()
    total_point = 0
    add_point = 0

    for i, ch in enumerate(ox_str):
        if ch == 'O':
            total_point += 1
            add_point += 1
            if i != 0 and ox_str[i-1] == 'O':
                total_point += add_point
            else:
                add_point = 0
        else:
            continue

    print(total_point)