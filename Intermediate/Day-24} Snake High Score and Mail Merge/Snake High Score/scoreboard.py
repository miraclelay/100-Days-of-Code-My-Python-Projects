from turtle import Turtle
ALIGMENT = "center"
FONT_1 = ("Courier", 24, "normal")
FONT_2 = ("Times New Roman", 30, "normal")




class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        file=open("data.txt",mode="r")
        self.high_score =int(file.read())

        self.penup()
        self.color("white")
        self.goto(0,270)
        self.penup()
        self.hideturtle()

        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score:{self.score} Highest Score:{self.high_score}", align="center", font=FONT_1)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
        self.score = 0
        self.update_scoreboard()
        with open("data.txt",mode="w") as file:
            file.write(f"{self.high_score}")

    # def game_over(self):
    #     self.goto(0,0)
    #     self.write("Game Over", align=ALIGMENT, font=FONT_2)

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()




