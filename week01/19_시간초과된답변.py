a, b, c = map(int, input().split())
# a 낮에 올라가는 수
# b 밤에 미끌어 지는 수
# c 나무의 총 길이
now_position = 0
day = 0

while now_position < c:
    now_position += a
    day += 1
    if now_position >= c:
        print(day)
        break
    else:
        now_position -= b
