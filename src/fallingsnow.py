import turtle
import random
import time

score = 0
lives = 3

wn = turtle.Screen()
wn.title("Snow Catcher")
wn.bgcolor("white")
wn.bgpic("winter background.gif")
wn.setup(width=800, height=600)
wn.tracer(0)

wn.register_shape("snowball.gif")
wn.register_shape("coal.gif")
wn.register_shape("basket.gif")

#Added player
player = turtle.Turtle()
player.speed(0)
player.shape("basket.gif")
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
    snow_ball.shape("snowball.gif")
    snow_ball.color("blue")
    snow_ball.penup()
    snow_ball.goto(-100, 250)
    snow_ball.speed = random.randint(1, 2)
    snow_balls.append(snow_ball)

coals = []
# Added coal
for _ in range(5):
    coal = turtle.Turtle()
    coal.speed(0)
    coal.shape("coal.gif")
    coal.color("black")
    coal.penup()
    coal.goto(100, 250)
    coal.speed = random.randint(1, 2)
    coals.append(coal)

# Pen
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.goto(0, 260)
font = ("Goudy Stout", 24, "normal")
pen.write("Score: {} Lives: {}".format(score, lives), align="center", font=font)

canvas = wn.getcanvas()
canvas.focus_force()

def go_left(event=None):
    player.direction = "left"

def go_right(event=None):
    player.direction = "right"

game_over = False

def show_game_over():
    global game_over
    game_over = True
    player.hideturtle()
    for sb in snow_balls:
        sb.hideturtle()
    for c in coals:
        c.hideturtle()
    pen.clear()
    pen.goto(0, 20)
    pen.write("GAME OVER", align="center", font=("Goudy Stout", 36, "normal"))
    pen.goto(0, -30)
    pen.write("Final Score: {}".format(score), align="center", font=("Goudy Stout", 20, "normal"))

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
        x -= 2
        player.setx(x)

    if player.direction == "right":
        x = player.xcor()
        x += 2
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
        if snow_ball.distance(player) < 40:
            x = random.randint(-380, 380)
            y = random.randint(300, 400)
            snow_ball.goto(x, y)
            score += 10
            pen.clear()
            pen.write("Score: {} Lives: {}".format(score, lives), align="center", font=font)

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
        if coal.distance(player) < 40:
            x = random.randint(-380, 380)
            y = random.randint(300, 400)
            coal.goto(x, y)
            score -= 10
            lives -= 1
            if lives <= 0:
                lives = 0
                show_game_over()
                break
            pen.clear()
            pen.write("Score: {} Lives: {}".format(score, lives), align="center", font=font)
    if game_over:
        wn.update()
        break

    wn.update()
    time.sleep(0.01)
wn.mainloop()