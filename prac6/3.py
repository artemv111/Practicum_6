n, m = map(int, input().split('x'))
k=int(input())
if k % m == 0:
    rows = k // m
    if 1 <= rows <= n - 1:
        print('успешно')
elif k % n == 0:
    cols = k // n
    if 1 <= cols <= m - 1:
        print('успешно')
else:
    print('неосуществимо')