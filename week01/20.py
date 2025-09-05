# 소수판별

# 짝수면 거른다.
# 3부터 시작해서 본인의 수까지 나누어 떨어지는 수가 있으면 거른다
for _ in range(5):
    a = int(input())

    if (a <= 2 or a%2 == 0): continue
    
    for i in range(3, a + 1):
        if a % i == 0:
            print(' ::: a')
            break

        print(' ::: b')

    print(' ::: c')

print(' ::: d')

# for i in range(3, 5 + 1):
#     print(i)