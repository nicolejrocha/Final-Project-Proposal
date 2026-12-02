import turtle
import time

wn = turtle.Screen()
wn.title("Snow Catcher")
wn.bgcolor("white")
wn.setup(width=800, height=600)
wn.tracer(0)

#Added player
player = turtle.Turtle()
player.speed(0)
player.shape("square")
player.color("blue")
player.penup()
player.goto(0, -250)
player.direction = "stop"

canvas = wn.getcanvas()
canvas.focus_force()

def go_left(event=None):
    player.direction = "left"

def go_right(event=None):
    player.direction = "right"

canvas.bind("<Left>", go_left)
canvas.bind("<Right>", go_right)
canvas.bind("<a>", go_left)
canvas.bind("<d>", go_right)

# Keyboard Controls
wn.listen()
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

#Game loop
while True:
    
    if player.direction == "left":
        x = player.xcor()
        x -= 3
        player.setx(x)

    if player.direction == "right":
        x = player.xcor()
        x += 3
        player.setx(x)
    wn.update()
    time.sleep(0.01)
wn.mainloop()