import turtle
xc1 = int(input())
yc1 = int(input())
r1 = int(input())
xc2 = int(input())
yc2 = int(input())
r2 = int(input())
pen = turtle.Turtle()
pen.up()
pen.goto(xc1, yc1-r1)
pen.down()
pen.circle(r1)
pen.up()
pen.goto(xc2, yc2-r2)
pen.down()
pen.circle(r2)
turtle.done()
c_dist = ( (xc1-xc2)**2 + (yc1-yc2)**2)**0.5
if c_dist == r1+r2:
    print("Окружности имеют внешнее касание")
elif c_dist > r1+r2:
    print("Окружности лежат одна вне другой, не касаясь")
elif c_dist + r2 == r1 or c_dist + r2 == r1:
    print("Окружности имеют внутреннее касание")
elif c_dist + r2 < r1 or c_dist + r2 < r1:
    print("Одна окружность лежит внутри другой, не касаясь")
else:
    print("Окружности пересекаются")