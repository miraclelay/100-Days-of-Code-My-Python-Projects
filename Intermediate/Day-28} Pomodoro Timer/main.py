from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#FFE4F6"
RED = "#e7305b"
GREEN = "#4ADD82"
YELLOW = "#f7f5dd"
FONT_NAME = "Arial"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps=0

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    start_button.config(state="normal")
    reset_button.config(state="disabled")
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text=" Timer ", fg = GREEN)
    check_label.config(text="")
    global reps
    reps = 0



# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    start_button.config(state="disabled")
    reset_button.config(state="normal")
    global reps
    global row
    reps += 1
    work_sec = WORK_MIN*60
    short_break_sec = SHORT_BREAK_MIN*60
    long_break_sec = LONG_BREAK_MIN*60


    if reps %8 == 0:
        timer_label.config(text="Break🥳",  fg=RED, font=("Courier", 35, "bold"))
        count_down(long_break_sec)

    elif reps %2 == 0:
        timer_label.config(text="Break☕", fg ="#F599C6" , bg=PINK, font=("Courier", 35, "bold"))
        count_down(short_break_sec)
    else:
        timer_label.config(text= " Work💻 ",fg=GREEN, font=("Courier", 35, "bold"))
        count_down(work_sec)








# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    global text
    count_min = math.floor(count/60)
    count_sec = count%60

    if count_sec<10:
        count_sec = f"0{count_sec}"
    if count_min<10:
        count_min = f"0{count_min}"

    canvas.itemconfig(timer_text, text = f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        text = ""
        if reps % 2 == 0:
            text += "✔"
            check_label.config(text=text)





# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.minsize(width=300, height=400)
window.config(padx=70, pady=50, bg=PINK)






canvas = Canvas(width=206,height=224, bg=PINK,  highlightthickness=0)
tomato_img = PhotoImage(file = "tomato.png")
canvas.create_image(103, 112, image=tomato_img)

timer_text = canvas.create_text(103, 130, text="00:00", fill="white", font=(FONT_NAME, 30, "bold"))
canvas.grid(row=1, column=1)

timer_label = Label(text = " Timer ", fg=GREEN, bg=PINK,width=7, anchor="w", font=("Courier", 35, "bold"))
timer_label.grid(row=0, column=1)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(row=2, column=0)

reset_button = Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_button.grid(row=2, column=2)

check_label = Label(text="", fg=GREEN, bg=PINK, font=("Courier", 10, "bold"))
check_label.grid(row=3, column=1)

window.resizable(False, False)


window.mainloop()