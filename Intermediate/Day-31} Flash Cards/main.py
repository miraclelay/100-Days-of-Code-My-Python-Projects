
from tkinter import *
import pandas
from random import choice, random



BACKGROUND_COLOR = "#B1DDC6"

try:
    data = pandas.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("./data/french_words.csv")
    cards = original_data.to_dict(orient="records")
else:
    cards = data.to_dict(orient="records")

#------------------------------Correct-Wrong Buttons--------------------------------#
def correct():

    cards.remove(word)
    print(len(cards))
    data = pandas.DataFrame(cards)


    print(word)


    data.to_csv("./data/words_to_learn.csv", index=False)
    next_card()


#------------------------------Show Translation--------------------------------#
def flip_card():

    canvas.itemconfig(text_language, text="English", fill="white")
    canvas.itemconfig(text_word, text=word["English"], fill="white")
    canvas.itemconfig(back_ground, image=back_img)
    print(word["English"])

#-----------------------Read Data Pick Words with Buttons------------------------#

def next_card():
    global flip_timer,word

    window.after_cancel(flip_timer)
    word = choice(cards)
    canvas.itemconfig(text_language, text="French", fill="black")
    canvas.itemconfig(text_word, text=word["French"], fill="black")
    canvas.itemconfig(back_ground, image=front_img)
    flip_timer=window.after(3000, func=flip_card)




#---------------------------UI Settings----------------------------#
window = Tk()
window.title("Flashy")
window.minsize(400, 300)
window.config(padx=50, pady=50,background=BACKGROUND_COLOR)
flip_timer=window.after(3000, func=flip_card)


canvas = Canvas(width=800, height=526)
canvas.grid(row=0, column=0, columnspan=2, rowspan=1)
front_img = PhotoImage(file="./images/card_front.png")
back_ground= canvas.create_image(400, 263, image=front_img)

back_img = PhotoImage(file="./images/card_back.png")


canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
text_language = canvas.create_text(400, 150, text="Title", font=("Arial", 40, "italic"))
text_word = canvas.create_text(400, 263, text="word", font=("Arial", 50, "bold"))

right_image = PhotoImage(file="./images/right.png")

right_button = Button(image=right_image, highlightthickness=0,command = correct)
right_button.grid(row=1, column=1)

wrong_image = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0, command = next_card)
wrong_button.grid(row=1, column=0)


next_card()


window.mainloop()

