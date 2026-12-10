import turtle

t = turtle.Turtle()
t.speed(0)

# ohišje semaforja
t.penup()
t.goto(-50, -160)
t.pendown()
t.fillcolor("black")
t.begin_fill()
for i in range(2):
    t.forward(100)
    t.left(90)
    t.forward(320)
    t.left(90)
t.end_fill()

# tri luči
barve = ["green", "yellow", "red"]
y = -140
for barva in barve:
    t.penup()
    t.goto(0, y)
    t.pendown()
    t.fillcolor(barva)
    t.begin_fill()
    t.circle(40)
    t.end_fill()
    y = y + 100

t.hideturtle()
turtle.done()
