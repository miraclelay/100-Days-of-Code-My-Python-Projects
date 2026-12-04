from tkinter import *

window = Tk()
window.title("Mile to Kilometer Converter")
window.minsize(width=100, height=100)
window.config(padx=20, pady=20)

my_label = Label(text = "is equal to")
my_label.grid(row=1, column=0)

number_entry = Entry(width=7)
number_entry.grid(row=0, column=1)

number_label = Label(text = "0")
number_label.grid(row=1, column=1)

def button_clicked():
    km_value = round(float(number_entry.get()) * 1.60934)
    number_label.config(text=km_value)

my_button = Button(text = "Calculate", command = button_clicked)
my_button.grid(row=2, column=1)

a_label = Label(text = "Miles")
a_label.grid(row=0, column=2)

a_label_2 = Label(text = "Km")
a_label_2.grid(row=1, column=2)

print(number_entry.get())





window.mainloop()