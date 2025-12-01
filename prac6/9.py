import turtle

turtle.setup(800, 600)

turtle.speed(0)
turtle.hideturtle()

print("Введите параметры первой окружности:")
x1 = float(input("Центр X1: "))
y1 = float(input("Центр Y1: "))
r1 = float(input("Радиус R1: "))

print("\nВведите параметры второй окружности:")
x2 = float(input("Центр X2: "))
y2 = float(input("Центр Y2: "))
r2 = float(input("Радиус R2: "))

turtle.penup()
turtle.goto(x1, y1 - r1)
turtle.pendown()
turtle.color("blue")
turtle.circle(r1)

turtle.penup()
turtle.goto(x1, y1)
turtle.dot(5, "black")

turtle.penup()
turtle.goto(x2, y2 - r2)
turtle.pendown()
turtle.color("red")
turtle.circle(r2)

turtle.penup()
turtle.goto(x2, y2)
turtle.dot(5, "black")

distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2)**0.5

sum_rad = r1 + r2
diff_rad = abs(r1 - r2)

if distance > sum_rad:
    print("Окружности лежат одна вне другой, не касаясь")
elif abs(distance - sum_rad) < 0.000001:
    print("Окружности имеют внешнее касание")
elif distance < sum_rad and distance > diff_rad:
    print("Окружности пересекаются")
elif abs(distance - diff_rad) < 0.000001 and distance > 0:
    print("Окружности имеют внутреннее касание")
elif distance < diff_rad:
    print("Одна окружность лежит внутри другой, не касаясь")
elif distance == 0:
    if r1 == r2:
        print("Окружности совпадают")
    else:
        print("Одна окружность лежит внутри другой (концентрические)")
turtle.done()
