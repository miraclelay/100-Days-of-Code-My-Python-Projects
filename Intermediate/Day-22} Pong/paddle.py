import time
from random import randint
from turtle import Turtle,Screen

#The paddle class needs to inherit from Turtle
class Paddle(Turtle):
    def __init__(self, x,y):
        super().__init__()
        self.shape("square")
        self.penup()
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.goto(x,y)


    def up(self):
        new_y = self.ycor()+20
        self.goto(self.xcor(), new_y)

    def down(self):
        new_y = self.ycor()-20
        self.goto(self.xcor(), new_y)











