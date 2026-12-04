import turtle
import pandas
screen = turtle.Screen()
screen.title("US State Game")


image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

data=pandas.read_csv("50_states.csv")
guessed_states = []
all_states = data.state.to_list()



print(all_states)
while len(guessed_states)<50:
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 States Correct",prompt="What's another state's name?").title() #All writing types will be converted to purposed shape
    if answer_state =="Exit":
        missing_states=[state for state in all_states if state not in guessed_states]
        print(missing_states)
        with open("./missing_states.csv", "w") as data_file:
            data_file.write(missing_states)
        break

    if answer_state in all_states:
        guessed_states.append(answer_state)
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data=data[data.state==answer_state]
        t.goto(state_data.x.item(), state_data.y.item())   #Item extracts code from number, otherwise it would be 32 170.0
        t.write(state_data.state.item())



screen.exitonclick()









#
#
#
# while len(guessed_states) < 50:
#     .title()
#
#     if answer_state in all_states:
#         guessed_states.append(answer_state)
#         t=turtle.Turtle()
#         t.hideturtle()
#         t.penup()
#         state_data=data[data.state == answer_state]
#         t.goto(state_data.x.item(), state_data.y.item())
#         t.write(answer_state)
#






# turtle.onscreenclick(get_mouse_click_coor)
turtle.mainloop()





