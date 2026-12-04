from turtle import Turtle

FONT = ("Arial", 30, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("black")
        self.penup()
        self.hideturtle()
        self.goto(-210, 250)
        self.update_score()

    def increase_score(self):
        self.score += 1
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Level:{self.score}", align="center", font=FONT)


    def game_over(self):
        self.goto(0, 0)
        self.write("Game Over", align="center", font=FONT)

