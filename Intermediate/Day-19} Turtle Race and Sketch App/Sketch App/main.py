#A sketch app
from turtle import Turtle, Screen
tim = Turtle()
screen = Screen()
screen.listen()
tim.color("yellow")
def move_forward():
    tim.forward(10)
def move_back():
    tim.backward(10)
def turn_left():
    tim.left(10)
def turn_right():
    tim.right(10)
def direction():
    tim.setheading(tim.heading()+ 10)
def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()
screen.onkey(move_forward, "Up")
screen.onkey(move_back, "Down")
screen.onkey(turn_left, "Left")
screen.onkey(turn_right, "Right")
screen.onkey(direction, "d")
screen.onkey(clear, "c")
screen.exitonclick()
