import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
cars=CarManager()
player =Player()


screen.listen()
screen.onkey(player.up, "Up")
scoreboard = Scoreboard()


game_is_on = True
while game_is_on:

    screen.update()
    time.sleep(0.1)
    cars.create_car()
    cars.move()
    #Detect collision with cars
    for car in cars.all_cars:
        if player.distance(car)<20:
            scoreboard.game_over()
            game_is_on = False
            print("You Lose")
    # Detect when the player has reached the other side
    if player.ycor()>280:
        scoreboard.increase_score()
        cars.increase_speed()
        player.reset_player()









screen.exitonclick()

