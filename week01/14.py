"""
a: 합을 구해야 하는 정수 n개가 저장되어 있는 리스트
"""
def solve(a: list):
    ans = 0
    for i in a:
        ans += i
    return ans

print(solve())