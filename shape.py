import turtle
turtle.Screen().bgcolor("black")
turtle.Screen().setup(450,500)
polygon=turtle.Turtle()

for i in range(10):
    polygon.color("white")
    polygon.forward(100)
    polygon.angle(36)
turtle.done()