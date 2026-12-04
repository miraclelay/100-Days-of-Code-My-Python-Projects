from turtle import Turtle
ALIGMENT = "center"
FONT_1 = ("Courier", 24, "normal")
FONT_2 = ("Times New Roman", 30, "normal")




class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.color("white")
        self.goto(0,270)
        self.penup()
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score: {self.score}", align="center", font=FONT_1)

    def game_over(self):
        self.goto(0,0)
        self.write("Game Over", align=ALIGMENT, font=FONT_2)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

