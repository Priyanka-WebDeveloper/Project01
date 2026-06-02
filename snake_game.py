import turtle
import time
import random
import os

# GAME VARIABLES
delay = 0.1
score = 0
high_score = 0
game_started = False
paused = False

# Load High Score
if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as file:
        high_score = int(file.read())

# WINDOW SETUP
wn = turtle.Screen()
wn.title("Advanced Snake Game")
wn.bgcolor("#111111")
wn.setup(width=700, height=700)
wn.tracer(0)

# BORDER
border = turtle.Turtle()
border.speed(0)
border.color("white")
border.penup()
border.goto(-300, -300)
border.pendown()

for _ in range(4):
    border.forward(600)
    border.left(90)

border.hideturtle()

# SNAKE HEAD
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Snake Eyes
eye1 = turtle.Turtle()
eye1.shape("circle")
eye1.color("black")
eye1.penup()

eye2 = turtle.Turtle()
eye2.shape("circle")
eye2.color("black")
eye2.penup()

# FOOD
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

food_colors = ["red", "yellow", "blue", "purple", "orange"]

segments = []

# SCORE BOARD
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 310)

# START SCREEN
menu = turtle.Turtle()
menu.speed(0)
menu.color("cyan")
menu.penup()
menu.hideturtle()

def show_menu():
    menu.clear()

    menu.goto(0, 120)
    menu.write("🐍 ADVANCED SNAKE GAME 🐍",
               align="center",
               font=("Arial", 28, "bold"))

    menu.goto(0, 40)
    menu.write("Press SPACE to Start",
               align="center",
               font=("Arial", 20, "normal"))

    menu.goto(0, -10)
    menu.write("Arrow Keys → Move Snake",
               align="center",
               font=("Arial", 16, "normal"))

    menu.goto(0, -50)
    menu.write("P → Pause Game",
               align="center",
               font=("Arial", 16, "normal"))

show_menu()

# UPDATE SCORE
def update_score():
    pen.clear()
    pen.write(
        f"Score: {score}    High Score: {high_score}",
        align="center",
        font=("Arial", 24, "bold")
    )

update_score()

# MOVE FUNCTIONS
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

# START GAME
def start_game():
    global game_started

    if not game_started:
        game_started = True
        menu.clear()
        game_loop()


# PAUSE GAME

def pause_game():
    global paused
    paused = not paused

# MOVE SNAKE
def move():

    if head.direction == "up":
        head.sety(head.ycor() + 20)

    if head.direction == "down":
        head.sety(head.ycor() - 20)

    if head.direction == "left":
        head.setx(head.xcor() - 20)

    if head.direction == "right":
        head.setx(head.xcor() + 20)

# UPDATE EYES POSITION
def update_eyes():

    x = head.xcor()
    y = head.ycor()

    if head.direction == "right":
        eye1.goto(x + 6, y + 6)
        eye2.goto(x + 6, y - 6)

    elif head.direction == "left":
        eye1.goto(x - 6, y + 6)
        eye2.goto(x - 6, y - 6)

    elif head.direction == "up":
        eye1.goto(x - 6, y + 6)
        eye2.goto(x + 6, y + 6)

    elif head.direction == "down":
        eye1.goto(x - 6, y - 6)
        eye2.goto(x + 6, y - 6)

# RESET GAME
def reset_game():
    global score, delay

    time.sleep(1)

    head.goto(0, 0)
    head.direction = "stop"

    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()

    score = 0
    delay = 0.1

    update_score()

# GAME LOOP
def game_loop():

    global score, high_score, delay

    wn.update()

    if not paused:

        # Border collision
        if (head.xcor() > 290 or head.xcor() < -290 or
                head.ycor() > 290 or head.ycor() < -290):

            reset_game()

        # Food collision
        if head.distance(food) < 20:

            x = random.randint(-280, 280)
            y = random.randint(-280, 280)

            food.goto(x, y)
            food.color(random.choice(food_colors))

            # New segment
            segment = turtle.Turtle()
            segment.speed(0)
            segment.shape("square")
            segment.color("green")
            segment.penup()

            segments.append(segment)

            # Increase speed
            delay -= 0.001

            # Score
            score += 10

            if score > high_score:
                high_score = score

                with open("highscore.txt", "w") as file:
                    file.write(str(high_score))

            update_score()

        # Move body
        for index in range(len(segments)-1, 0, -1):

            x = segments[index-1].xcor()
            y = segments[index-1].ycor()

            segments[index].goto(x, y)

        if len(segments) > 0:
            segments[0].goto(head.xcor(), head.ycor())

        move()


        update_eyes()

        # Body collision
        for segment in segments:

            if segment.distance(head) < 20:
                reset_game()

    wn.ontimer(game_loop, int(delay * 1000))


# KEYBOARD BINDINGS

wn.listen()

wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

wn.onkeypress(start_game, "space")
wn.onkeypress(pause_game, "p")

# MAIN LOOP
wn.mainloop()
