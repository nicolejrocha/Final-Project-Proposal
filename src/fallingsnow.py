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

# List of snowballs
snow_balls = []

# Added snow_balls
for _ in range(10): 
    snow_ball = turtle.Turtle()
    snow_ball.speed(0)
    snow_ball.shape("circle")
    snow_ball.color("blue")
    snow_ball.penup()
    snow_ball.goto(-100, 250)
    snow_ball.speed = random.randint(1, 4)
    snow_balls.append(snow_ball)

coals = []
# Added coal
for _ in range(10):
    coal = turtle.Turtle()
    coal.speed(0)
    coal.shape("circle")
    coal.color("black")
    coal.penup()
    coal.goto(100, 250)
    coal.speed = random.randint(1, 4)
    coals.append(coal)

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
    for snow_ball in snow_balls:
        y = snow_ball.ycor()
        y -= snow_ball.speed
        snow_ball.sety(y)

        # Goes off screen
        if y < -300:
            x = random.randint(-380, 380)
            y = random.randint(300, 400)
            snow_ball.goto(x, y)

        # Collision with Player
        if snow_ball.distance(player) < 20:
            x = random.randint(-380, 380)
            y = random.randint(300, 400)
            snow_ball.goto(x, y)

    # Moving Coal
    for coal in coals:
        y = coal.ycor()
        y -= coal.speed
        coal.sety(y)

        # Goes off screen
        if y < -300:
            x = random.randint(-380, 380)
            y = random.randint(300, 400)
            coal.goto(x, y)

        # Collision with Player
        if coal.distance(player) < 20:
            x = random.randint(-380, 380)
            y = random.randint(300, 400)
            coal.goto(x, y)

    wn.update()
    time.sleep(0.01)
wn.mainloop()