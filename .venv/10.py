import turtle
a1 = tuple(map(int, input().split()))
c1 = tuple(map(int, input().split()))
a2 = tuple(map(int, input().split()))
c2 = tuple(map(int, input().split()))
x1, y1 = c1[0]-a1[0], abs(c1[1]-a1[1])
x2, y2 = c2[0]-a2[0], abs(c2[1]-a2[1])
pen = turtle.Turtle()
pen.up()
pen.goto(min(a1[0], c1[0]), max(a1[1], c1[1]))
pen.down()
pen.forward(x1)
pen.right(90)
pen.forward(y1)
pen.right(90)
pen.forward(x1)
pen.right(90)
pen.forward(y1)
pen.up()

pen.goto(min(a2[0], c2[0]), max(a2[1], c2[1]))
pen.down()
pen.right(90)
pen.forward(x2)
pen.right(90)
pen.forward(y2)
pen.right(90)
pen.forward(x2)
pen.right(90)
pen.forward(y2)
pen.up()
for i in [a1, c1, a2, c2]:
    pen.goto(i[0], i[1])
    pen.dot(4, "red")
turtle.done()

if c2[0] < a1[0] or c1[0] < a2[0] or a1[1] < c2[1] or a2[1] < c1[1]:
    print("Прямоугольники лежат вне друг друга, не касаясь")
elif c2[1]<c1[1] and a1[1]<a2[1] and c2[0]>c1[0] and a1[0]>a2[0] or \
c1[1]<c2[1] and a2[1]<a1[1] and c1[0]>c2[0] and a2[0]>a1[0]:
    print("Один прямоугольник лежит внутри другого, не касаясь")
elif c2[0] == a1[0] and any(c2[1]<=a1[1]<=a2[1], c2[1]<=c1[1]<=a2[1]) or \
c1[0] == a2[0] and any(c2[1]<=a1[1]<=a2[1], c2[1]<=c1[1]<=a2[1]) or \
c2[1] == a1[1] and any(c2[0]>=a1[0]>=a2[0], c2[0]<=c1[0]<=a2[0]) or \
a2[1] == c1[1] and any(c1[0]>=a2[0]>=a1[0], c1[0]<=c2[0]<=a1[0]):
    print("Прямоугольники имеют касание")
else:
    print("Прямоугольники имеют пересечение")





