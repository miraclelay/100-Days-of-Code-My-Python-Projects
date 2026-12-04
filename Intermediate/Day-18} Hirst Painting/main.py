
import colorgram
# Extracting RGB from a picture
rgb_colors =[]
colors =colorgram.extract('download.jpg', 30)
for color in colors:
    r=color.rgb.r
    g=color.rgb.g
    b=color.rgb.b
    rgb_colors.append((r,g,b))
print(rgb_colors)
# -------------------------------------------------
#Drawing dots
import turtle as t
import random
t.colormode(255)
tim=t.Turtle()
screen = t.Screen()
tim.pensize(10)
# tim.color("red")
new_color = [(236, 232, 224), (229, 233, 239), (239, 230, 235), (227, 235, 230), (194, 163, 106), (70, 90, 123), (143, 169, 187), (134, 91, 54), (215, 206, 129), (143, 65, 87), (32, 40, 64), (187, 143, 159), (124, 30, 54), (76, 16, 32), (140, 181, 149), (160, 153, 52), (46, 57, 96), (173, 98, 113), (50, 33, 25), (102, 121, 163), (218, 174, 188), (64, 119, 106), (182, 188, 210), (88, 149, 109), (168, 201, 208), (174, 206, 172), (74, 73, 36), (221, 182, 172), (86, 143, 159), (185, 100, 83)]
tim.speed("fastest")
#
def quick_dot(x, y, size=20, color="black"):
 """Moves to (x, y) and draws a dot without leaving lines."""
 tim.penup()  # Pull pen up so it doesn't draw lines while moving
 tim.goto(x, y)  # Teleport to the coordinates
 tim.dot(size, color)

for x in range(-200, 200, 40):     # Loops through X coordinates 40 is for skipped coordinates
    for y in range(-200, 200, 40): # Loops through Y coordinates
        quick_dot(x, y, size=15, color=random.choice(new_color))



screen.exitonclick()