import turtle
import random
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
player.color("red")
player.penup()
player.goto(0, -250)
player.direction = "stop"

#Added snow_balls
snow_balls = turtle.Turtle()
snow_balls.speed(0)
snow_balls.shape("circle")
snow_balls.color("blue")
snow_balls.penup()
snow_balls.goto(0, 250)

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

    # Moving snow_balls
    y = snow_balls.ycor()
    y -= 3
    snow_balls.sety(y)

    # Goes off screen
    if y < -300:
        x = random.randint(-380, 380)
        y = random.randint(300, 400)
        snow_balls.goto(x, y)

    # Collision with Player
    if snow_balls.distance(player) < 20:
        x = random.randint(-380, 380)
        y = random.randint(300, 400)
        snow_balls.goto(x, y)

    wn.update()
    time.sleep(0.01)
wn.mainloop()