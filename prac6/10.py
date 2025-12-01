import turtle


turtle.setup(800, 600)
turtle.speed(0)
turtle.hideturtle()

x1_left = float(input("Левый X1: "))
y1_top = float(input("Верхний Y1: "))
x1_right = float(input("Правый X1: "))
y1_bottom = float(input("Нижний Y1: "))

x2_left = float(input("Левый X2: "))
y2_top = float(input("Верхний Y2: "))
x2_right = float(input("Правый X2: "))
y2_bottom = float(input("Нижний Y2: "))


turtle.penup()
turtle.goto(x1_left, y1_top)
turtle.pendown()
turtle.color("blue")
turtle.goto(x1_right, y1_top)
turtle.goto(x1_right, y1_bottom)
turtle.goto(x1_left, y1_bottom)
turtle.goto(x1_left, y1_top)

turtle.penup()
turtle.goto(x2_left, y2_top)
turtle.pendown()
turtle.color("red")
turtle.goto(x2_right, y2_top)
turtle.goto(x2_right, y2_bottom)
turtle.goto(x2_left, y2_bottom)
turtle.goto(x2_left, y2_top)

no_peresech = (x1_right < x2_left or x1_left > x2_right or  y1_bottom > y2_top or  y1_top < y2_bottom)

touch = (x1_right == x2_left or x1_left == x2_right or y1_bottom == y2_top or y1_top == y2_bottom)

first_inside_second = (x1_left >= x2_left and x1_right <= x2_right and y1_bottom >= y2_bottom and y1_top <= y2_top)

second_inside_first = (x2_left >= x1_left and x2_right <= x1_right and y2_bottom >= y1_bottom and y2_top <= y1_top)

if first_inside_second or second_inside_first:
    if touch:
        print("Прямоугольники имеют касание (один внутри другого)")
    else:
        print("Один прямоугольник лежит внутри другого, не касаясь")
elif touch and not no_peresech:
    print("Прямоугольники имеют касание")
elif no_peresech:
    print("Прямоугольники лежат вне друг друга, не касаясь")
else:
    print("Прямоугольники имеют пересечение")

turtle.done()