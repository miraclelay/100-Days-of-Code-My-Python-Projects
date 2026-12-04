from tkinter import *
from tkinter import messagebox
from random import randint,choice, shuffle
import json
#-----------------------------FIND PASSWORD---------------------------------------#
def find_password():
    website = website_entry.get()
    if len(website) == 0:
        messagebox.showinfo("Oops", "Please make a entry")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
                if website in data:
                    email = data[website]["email"]
                    password = data[website]["password"]
                    messagebox.showinfo(title=website, message=f"Your email: {email}\nYour password: {password}")
                else:
                    messagebox.showerror("Oops", f"No details for {website} exists.")
        except FileNotFoundError:
            messagebox.showinfo(title="Error", message="There is no file!")





# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_list = [choice(letters) for a in range(randint(8, 10)) ]
    password_list += [choice(symbols) for b in range(randint(2, 4)) ]
    password_list += [choice(numbers) for c in range(randint(2, 4)) ]

    shuffle(password_list)

    # password = ""
    # for char in password_list:
    #   password += char

    password = "".join(password_list)
    password_entry.insert(0, password)

    print(f"Your password is: {password}")

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

        website = website_entry.get()
        email = email_entry.get()
        password= password_entry.get()

        new_data = {
            website : {
            "email": email,
            "password": password,
        }
        }

        if len(website) == 0 or len(email) == 0 or len(password) == 0:
            messagebox.showerror("Oops", "Please don't leave any fields empty!")
        else:
            is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email}"
                                                          f" \nPassword: {password}\nIs it ok to save? ")
            if is_ok:
                try:
                    with open("data.json", "r") as data_file:
                        #Reading old data (JSON)
                        data = json.load(data_file)
                        print(data)
                        #file.write(f"{website}|{email}|{password}\n")
                except FileNotFoundError:
                    #If file is not found, create a new one
                    with open("data.json", "w") as data_file:
                        #Saving updated data (JSON)
                        json.dump(new_data, data_file, indent = 4)
                else:
                    # Updating old data with new data (JSON)
                    data.update(new_data)
                    with open("data.json", "w") as data_file:
                        #Saving updated data (JSON)
                        json.dump(data, data_file, indent = 4)
                finally:
                    for entry in (website_entry, password_entry):
                        entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.minsize(400, 300)
window.config(padx=20, pady=20)

canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1, columnspan=2)

website_label = Label(text="Website:")
website_label.grid(row=1, column=0)

email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

website_entry = Entry(width=24)
website_entry.grid(row=1, column=1, sticky="ew")

email_entry = Entry(width=31)
email_entry.grid(row=2, column=1)
email_entry.insert(0, "mirac.kavakli3@gmail.com")

password_entry = Entry(width=24)
password_entry.grid(row=3, column=1, sticky="ew")

search_button = Button(text="Search", width=18, command=find_password)
search_button.grid(row=1, column=2, sticky="ew", padx=(6, 0))

gen_pass_button = Button(
    text="Generate Password", width=18, command=generate_password
)
gen_pass_button.grid(row=3, column=2, sticky="ew", padx=(6, 0))

add_button = Button(text="Add", command=save)
add_button.grid(row=4, column=1, columnspan=2, sticky="ew")

window.mainloop()
