#Name:
#Mini-Project - Build Your Own Game!
'''
This is YOUR game. You are the designer. There are only two requirements:

  1. Your game must use USER INPUT — typed answers, key strokes, mouse clicks, etc.
  2. Your game must keep track of and DISPLAY A SCORE.

You have everything you need from Modules 1-6: variables, input(), if/elif/else,
while loops, for loops, lists, random, and turtle graphics.

======================= NEED AN IDEA? PICK ONE OF THESE =======================

  TERMINAL GAMES (use input(), great with while loops + random):
    - Number guessing: score points for guessing in fewer tries, play 5 rounds
    - Math quiz: random questions, +1 per right answer, show the final score
    - Rock, paper, scissors: first to 3 wins, show the running score
    - Trivia: store questions and answers in lists, loop through them

  TURTLE GAMES (use the mouse or keyboard, see the reminder below):
    - Click the turtle: it jumps to a random spot every time you click it
    - Turtle race: press a key to make your turtle dash to the finish line
    - Falling catch: move a paddle with the arrow keys to catch a falling dot

  ...or invent something completely new. Weird ideas are welcome.

============================ HELPFUL SNIPPETS ================================

  Typed input:
      guess = int(input("Your guess: "))

  Turtle keyboard input:
      screen = turtle.Screen()
      screen.onkey(move_left, "Left")     # calls move_left() on the left arrow
      screen.listen()

  Turtle mouse input:
      screen.onclick(jump)                # calls jump(x, y) on every click
      my_turtle.onclick(caught)           # only when the turtle itself is clicked

  Keeping and showing a score:
      score = 0
      score = score + 1                   # when the player earns a point
      print("Score:", score)              # terminal
      pen.write("Score: " + str(score))   # turtle (use a separate pen turtle)

  REMINDER for turtle games — to see your game in Codespaces: run it, open the
  PORTS tab, click port 6080 ("Turtle Desktop"), Connect, password: vscode

========================== LEVEL-UP IDEAS (optional) ==========================

  - Add lives: the game ends after 3 misses
  - Add difficulty: harder questions or a faster game as the score goes up
  - Add a high score: remember the best score across rounds with a variable
  - Add sound-off flair: ASCII art title screens, victory messages, emoji

==============================================================================
'''
import turtle
import time
import random

# --- Window Setup ---
win = turtle.Screen()
win.title("Pong by Python")
win.bgcolor("blue")
win.setup(width=800, height=600)
win.tracer(0)

# --- Score Tracking ---
score_a = 0
score_b = 0
# while score_a or score_b < 7:
#     for





# --- Paddle A (Left) ---
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.color("red")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-350, 0)

# --- Paddle B (Right) ---
paddle_b = turtle.Turtle()
paddle_b.speed(10)
paddle_b.shape("square")
paddle_b.color("green")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()
paddle_b.goto(350, 0)

# --- Ball ---
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
#SPEED OF DA BALL
ball.dx = 1.0
ball.dy = 1.0


# --- Pen (Score Display) ---
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A: 0  Player B: 0", align="center", font=("Courier", 24, "normal"))

# --- Movement Functions ---
def paddle_a_up():
    y = paddle_a.ycor()
    if y < 250: paddle_a.sety(y + 75)

def paddle_a_down():
    y = paddle_a.ycor()
    if y > -240: paddle_a.sety(y - 75)

def paddle_b_up():
    y = paddle_b.ycor()
    if y < 250: paddle_b.sety(y + 75)

def paddle_b_down():
    y = paddle_b.ycor()
    if y > -240: paddle_b.sety(y - 75)

# --- Keyboard Bindings ---
win.listen()
win.onkeypress(paddle_a_up, "w")
win.onkeypress(paddle_a_down, "s")
win.onkeypress(paddle_b_up, "i")
win.onkeypress(paddle_b_down, "k")

# --- Main Game Loop ---
while True:
    win.update()
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)
    

    

    # Top/Bottom boundary collision
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.dy *= -1

    # Right/Left boundary (Scoring)
    if ball.xcor() > 390:
        score_a += 1
        ball.goto(0, 0)
        ball.dx *= -1
        pen.clear()
        pen.write(f"Player A: {score_a}  Player B: {score_b}",
            align="center", font=("Courier", 24, "normal"))

    if ball.xcor() < -390:
        score_b += 1
        ball.goto(0, 0)
        ball.dx *= -1
        pen.clear()
        pen.write(f"Player A: {score_a}  Player B: {score_b}",
              align="center", font=("Courier", 24, "normal"))


    # Paddle collision
    if (340 < ball.xcor() < 360 and ball.ycor() < paddle_b.ycor() + 50 and ball.ycor() > paddle_b.ycor() - 50) or \
       (-360 < ball.xcor() < -340 and ball.ycor() < paddle_a.ycor() + 50 and ball.ycor() > paddle_a.ycor() - 50):
        ball.dx *= -1

    
        
    time.sleep(0.001)


    if score_b >= 10:
        pen.goto(0,0)
        pen.write("Player B Wins",
                align = "center",
                font=("Courier", 30, "normal"))
        break

    if score_a >= 10:
        pen.goto(0, 0)
        pen.write("Player A Wins!",
              align="center",
              font=("Courier", 30, "normal"))
        break
turtle.done()
    

    

