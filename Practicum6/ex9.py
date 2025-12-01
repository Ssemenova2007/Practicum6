xc1=int(input())
yc1=int(input())
R1=int(input())
xc2=int(input())
yc2=int(input())
R2=int(input())
import turtle
t=turtle.Turtle()
t.penup()
t.goto(xc1,yc1-R1)
t.pendown()
t.circle(R1)
t.penup()
t.goto(xc2,yc2-R2)
t.pendown()
t.circle(R2)
t.penup()
distance=((xc1-xc2)**2+(yc1-yc2)**2)**0.5
if distance>(R1+R2):
    print("Окружности лежат одна вне другой, не касаясь")
elif distance==(R1+R2):
    print("Окружности имеют внешнее касание")
elif distance==abs(R1-R2):
    print("Окружности имеют внутреннее касание")
elif distance<abs(R1-R2):
    print("Одна окружность лежит внутри другой, не касаясь")
else:
    print("Окружности пересекаются")
t.home()
turtle.done()