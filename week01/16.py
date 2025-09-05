for i in range(int(input())):
    count, input_str = input().split()

    for letter in input_str:
        print(int(count) * letter, end='')
    print()