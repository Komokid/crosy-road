import turtle

screen = turtle.Screen()
screen.setup(width = 1323, height = 837)
screen.bgpic("background.gif")

screen.register_shape("sizedchicken.gif")
screen.register_shape("CAR.gif")

character = turtle.Turtle()
character.shape("sizedchicken.gif")
character.penup()

screen_height = screen.window_height()
character.goto(0, -screen_height/2 + 50)

car = turtle.Turtle()
car.shape("CAR.gif")
car.penup()
car.goto(-screen.window_width()/2, 100)

car_speed = 10

def move_car():
    x = car.xcor() + car_speed
    right_edge = screen.window_width()/2 + 50

    if x > right_edge:
        car.goto(-screen.window_width()/2 -50, car.ycor())
    else:
        car.setx(x)
    
    screen.ontimer(move_car,50)
move_car()

def move_left():
    character.setx(character.xcor() -20)

def move_right():
    character.setx(character.xcor()+20)

def move_up():
    step = 20
    top_edge = screen.window_height()/2
    bottom_edge = -screen.window_height()/2

    new_y = character.ycor() + step

    if new_y >= top_edge:
        character.hideturtle()
        character.goto(0, bottom_edge)
        character.showturtle()
    else:
        character.sety(new_y)

def move_down():
    character.sety(character.ycor()-20)

screen.listen()
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")

turtle.mainloop()