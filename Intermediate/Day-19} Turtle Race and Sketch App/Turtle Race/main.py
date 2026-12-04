from turtle import Screen, Turtle, colormode
import random
screen = Screen()
colormode(255)
is_race_on =False
screen.setup(500,500)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color:")
print(user_bet)
new_color = [(236, 232, 224), (229, 233, 239), (239, 230, 235), (227, 235, 230), (194, 163, 106), (70, 90, 123), (143, 169, 187), (134, 91, 54), (215, 206, 129), (143, 65, 87), (32, 40, 64), (187, 143, 159), (124, 30, 54), (76, 16, 32), (140, 181, 149), (160, 153, 52), (46, 57, 96), (173, 98, 113), (50, 33, 25), (102, 121, 163), (218, 174, 188), (64, 119, 106), (182, 188, 210), (88, 149, 109), (168, 201, 208), (174, 206, 172), (74, 73, 36), (221, 182, 172), (86, 143, 159), (185, 100, 83)]
y_positions=[-70, -40, -10, 20, 50, 80]
colors=["red", "green", "blue", "yellow", "cyan", "pink"]
all_turtles=[]
all_turtles =[]
# six different colored turtles
for turtle_index in range(0,6):
    tim=Turtle()
    tim.color(colors[turtle_index])
    tim.shape("turtle")
    tim.penup()
    tim.goto(-200,y_positions[turtle_index])
    all_turtles.append(tim)

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in all_turtles:

        rand_distance=random.randint(0,10)
        turtle.forward(rand_distance)

        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            print(turtle.pencolor)
            print(f"The {winning_color} turtle win!")

            if user_bet==turtle.pencolor:
                print(f"You have won. The {winning_color} is the winner")
            else:
                print(f"You have lost. The {winning_color} is the winner")

screen.exitonclick()