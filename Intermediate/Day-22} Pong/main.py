from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from score_board import Scoreboard


screen=Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)

r_paddle=Paddle(350, 0)
l_paddle=Paddle(-350, 0)
ball=Ball()





screen.listen()
screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")
screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")
scoreboard = Scoreboard()

score = 0
game_is_on =True
while game_is_on:
    screen.update()
    time.sleep(ball.move_speed)    #it is moving in every refresh of the screen
    ball.move()
    #Detect collision with the walls
    if ball.ycor() > 250 or ball.ycor() < -250:
        ball.bounce_y()
    #Detect collision with the paddles
    #Right paddle
    if ball.distance(r_paddle)<50 and ball.xcor()>320:
        ball.bounce_x()
        print("Works")
    # Left paddle
    if ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
        print("ok")
    if ball.xcor()>390:

        scoreboard.increase_score_l()
        ball.reset_ball()
    if ball.xcor() < -390:
        scoreboard.increase_score_r()
        ball.reset_ball()




screen.exitonclick()