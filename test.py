import turtle
import random
import leaderboard

screen = turtle.Screen()
screen.setup(width=1323, height=837)
screen.bgpic("background.gif")

screen.register_shape("sizedchicken.gif")
screen.register_shape("CAR.gif")
screen.register_shape("CAR2.gif")
screen.register_shape("CAR3.gif")
screen.register_shape("log.gif")

# --- Ask for player name in terminal ---
player_name = input("Enter your name: ").strip()[:15]
if not player_name:
    player_name = "Player"

screen.tracer(0)  # Disable drawing while positioning turtles

car_shapes = ["CAR.gif", "CAR2.gif", "CAR3.gif"]

RIVER_Y = 150
RIVER_THRESHOLD = 40
LOG_SPEED = 6

character = turtle.Turtle()
character.shape("sizedchicken.gif")
character.penup()
character.goto(0, -screen.window_height()/2 + 50)

# --- Create multiple cars per lane ---
CAR_LANES = [290, -50, -280]
CARS_PER_LANE = 3
CAR_GAP_MIN = 300   # minimum gap between cars in a lane
CAR_GAP_MAX = 600   # maximum gap between cars in a lane

all_cars = []  # flat list of every car turtle

left_start = -screen.window_width()/2 - 50

for lane_y in CAR_LANES:
    x = left_start
    for _ in range(CARS_PER_LANE):
        c = turtle.Turtle()
        c.shape(car_shapes[random.randint(0, 2)])
        c.penup()
        c.goto(x, lane_y)
        all_cars.append(c)
        x -= random.randint(CAR_GAP_MIN, CAR_GAP_MAX)  # stagger behind

# --- Create multiple logs ---
LOGS_COUNT = 3
LOG_GAP_MIN = 350
LOG_GAP_MAX = 650

all_logs = []
x = left_start
for _ in range(LOGS_COUNT):
    lg = turtle.Turtle()
    lg.shape("log.gif")
    lg.penup()
    lg.goto(x, RIVER_Y)
    all_logs.append(lg)
    x -= random.randint(LOG_GAP_MIN, LOG_GAP_MAX)  # stagger behind

car_speed = 10
game_running = True
score = 0
river_frames = 0  # counts how many frames chicken has been in river without log

# Score display
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.color("white")
score_display.goto(-screen.window_width()/2 + 20, screen.window_height()/2 - 40)
score_display.write(f"Score: {score}", font=("Arial", 24, "bold"))

def update_score():
    global score, car_speed
    score += 1
    car_speed = min(10 + (score // 5) * 2, 30)
    score_display.clear()
    score_display.write(f"Score: {score}", font=("Arial", 24, "bold"))

def check_collision(car):
    x_threshold = 60
    y_threshold = 30
    return (abs(character.xcor() - car.xcor()) < x_threshold and
            abs(character.ycor() - car.ycor()) < y_threshold)

def is_on_log():
    for lg in all_logs:
        if (abs(character.xcor() - lg.xcor()) < 90 and
                abs(character.ycor() - lg.ycor()) < RIVER_THRESHOLD):
            return True
    return False

def is_in_river():
    return abs(character.ycor() - RIVER_Y) < RIVER_THRESHOLD

def game_over():
    global game_running
    game_running = False

    # Save score to leaderboard
    leaderboard.save_score(player_name, score)

    character.hideturtle()
    for c in all_cars:
        c.hideturtle()
    for lg in all_logs:
        lg.hideturtle()

    message = turtle.Turtle()
    message.hideturtle()
    message.penup()
    message.color("red")
    message.goto(0, 150)
    message.write("GAME OVER", align="center", font=("Arial", 64, "bold"))
    message.goto(0, 90)
    message.write(f"Final Score: {score}", align="center", font=("Arial", 36, "normal"))

    # Display leaderboard
    message.color("yellow")
    message.goto(0, 40)
    message.write("LEADERBOARD", align="center", font=("Arial", 28, "bold"))

    message.color("white")
    top_scores = leaderboard.get_top_scores(5)
    y_pos = 0
    for i, (name, sc) in enumerate(top_scores, 1):
        message.goto(0, y_pos)
        message.write(f"{i}. {name} - {sc}", align="center", font=("Arial", 22, "normal"))
        y_pos -= 35

    message.color("red")
    message.goto(0, y_pos - 20)
    message.write("Press R to Restart", align="center", font=("Arial", 28, "normal"))

def restart_game():
    if not game_running:
        screen.clearscreen()
        with open(__file__) as f:
            exec(f.read())

def move_log():
    if not game_running:
        return

    global river_frames

    right_edge = screen.window_width()/2 + 50
    left_start = -screen.window_width()/2 - 50

    for lg in all_logs:
        new_x = lg.xcor() + LOG_SPEED
        if new_x > right_edge:
            lg.hideturtle()
            lg.setx(left_start - random.randint(0, 200))
            lg.showturtle()
        else:
            lg.setx(new_x)

    if is_in_river():
        if is_on_log():
            river_frames = 0  # reset drowning counter
            # Carry the chicken with the log
            character.setx(character.xcor() + LOG_SPEED)
        else:
            river_frames += 1
            # Only drown after 5 frames — prevents instant death on entry
            if river_frames > 5:
                game_over()
                return
    else:
        river_frames = 0  # reset when they leave the river

    screen.ontimer(move_log, 50)

def move_cars():
    if not game_running:
        return

    right_edge = screen.window_width()/2 + 50
    left_start = -screen.window_width()/2 - 50

    for car in all_cars:
        x = car.xcor() + car_speed
        if x > right_edge:
            car.hideturtle()
            car.shape(car_shapes[random.randint(0, 2)])
            car.setx(left_start - random.randint(0, 200))
            car.showturtle()
        else:
            car.setx(x)

        if check_collision(car):
            game_over()
            return

    screen.ontimer(move_cars, 50)

screen.update()   # Show everything in place
screen.tracer(1)  # Re-enable normal drawing

move_cars()
move_log()

def move_left():
    if game_running:
        character.setx(character.xcor() - 20)

def move_right():
    if game_running:
        character.setx(character.xcor() + 20)

def move_up():
    if not game_running:
        return
    step = 20
    top_edge = screen.window_height()/2
    bottom_edge = -screen.window_height()/2

    new_y = character.ycor() + step
    if new_y >= top_edge:
        character.hideturtle()
        character.sety(bottom_edge + 50)
        character.showturtle()
    else:
        character.sety(new_y)

    update_score()

def move_down():
    if game_running:
        character.sety(character.ycor() - 20)

screen.listen()
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(restart_game, "r")

turtle.mainloop()