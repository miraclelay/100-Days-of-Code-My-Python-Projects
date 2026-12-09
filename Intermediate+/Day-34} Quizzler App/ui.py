from tkinter import *
THEME_COLOR = "#375362"
from quiz_brain import QuizBrain

class QuizInterface:
    def __init__(self,quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzer")
        self.window.geometry("350x500")
        self.window.config(bg=THEME_COLOR, padx=25, pady=25)

        self.canvas = Canvas(width=300, height=250,bg="white", highlightthickness=0 )
        self.text_question = self.canvas.create_text(150, 125, text="self.quiz", width=250, font=("Arial", 15, "italic"), fill=THEME_COLOR)
        self.canvas.grid(column=0, row=1, columnspan=2)

        self.score = Label(text="Score:0", fg="white", font=("Arial", 10, "bold"), bg=THEME_COLOR)
        self.score.grid(column=1, row=0)


        true_img = PhotoImage(file="images/true.png")
        self.correct_button = Button(image=true_img, highlightthickness=0, command=self.true_pressed )
        self.correct_button.grid(column=0, row=9, padx=20, pady=20)

        false_img = PhotoImage(file="images/false.png")
        self.false_button = Button(image=false_img, highlightthickness=0, command=self.true_pressed)
        self.false_button.grid(column=1, row=9, padx=20, pady=20 )
        self.get_next_question()
        self.window.mainloop()

    def get_next_question(self):
        if self.quiz.still_has_questions():
            self.canvas.config(bg="white")
            self.score.config(text="Score:" + str(self.quiz.score))
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.text_question, text=q_text)
        else:
            self.canvas.config(bg="white")
            self.canvas.itemconfig(self.text_question, text="You've reached of the end ot the questions.")
            self.correct_button.config(state="disabled")
            self.false_button.config(state="disabled")


    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)
