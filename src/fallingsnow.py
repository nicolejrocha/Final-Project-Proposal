import turtle

wn = turtle.Screen()
wn.title("Snow Catcher")
wn.bgcolor("white")
wn.setup(width=800, height=600)

player = turtle.Turtle()
player.speed(0)
player.shape("square")
player.color("blue")
player.penup()
player.goto(0, -250)



wn.mainloop()