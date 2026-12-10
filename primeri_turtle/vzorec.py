import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)

barve = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(36):
    t.color(barve[i % 6])
    for j in range(4):
        t.forward(120)
        t.right(90)
    t.right(10)

t.hideturtle()
turtle.done()
