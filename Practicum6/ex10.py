xleft1=int(input()) # верхняя левая координата (x) 1-го прямоугольника
xright1=int(input()) # нижняя правая координата (x) 1-го прямоугольника
yleft1=int(input()) # верхняя левая координата (y) 1-го прямоугольника
yright1=int(input()) # нижняя левая координата (y) 1-го прямоугольника
xleft2=int(input()) # верхняя левая координата (x) 2-го прямоугольника
xright2=int(input()) # нижняя правая координата (x) 2-го прямоугольника
yleft2=int(input()) # верхняя левая координата (y) 2-го прямоугольника
yright2=int(input()) # нижняя правая координата (y) 2-го прямоугольника
import turtle
t=turtle.Turtle()
t.penup()
t.goto(xleft1,yleft1)
t.pendown()
t.forward(abs(xleft1-xright1))
t.right(90)
t.forward(abs(yleft1-yright1))
t.right(90)
t.forward(abs(xleft1-xright1))
t.right(90)
t.forward(abs(yleft1-yright1))
t.right(90)
t.penup()
t.goto(xleft2,yleft2)
t.pendown()
t.forward(abs(xleft2-xright2))
t.right(90)
t.forward(abs(yleft2-yright2))
t.right(90)
t.forward(abs(xleft2-xright2))
t.right(90)
t.forward(abs(yleft2-yright2))
t.right(90)
t.penup()
if (xleft1>xleft2) and (yleft1>yleft2) and (xright1<xright2) and (yright1<yright2):
    print("Один прямугольник лежит внутри другого, не касаясь")
elif ((xleft1==xright2) and (yleft1==yright2)) or ((xleft2==xright1) and (yleft2==yright1)):
    print("Прямоугольники имеют касание")
elif (xright1<xleft2) or (xright2>xleft1) or (yright1<yleft2) or (yleft1>yright2):
    print("Прямоугольники лежат вне друг друга, не касаясь")
else:
    print("Прямоугольники имеют пересечение")
t.home()
turtle.done()