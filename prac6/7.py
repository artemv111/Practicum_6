k = int(input())

for box in range(k // 5 + 1):
    rest = k - box * 5
    if rest % 7 == 0:
        print('да')
        break
else:
    print("нет")
print(7//5)