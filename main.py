from tkinter import *
from tkinter import messagebox
import random
import pyperclip


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
# Password Generator Project
def passo():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letter = [random.choice(letters) for _ in range(nr_letters)]
    password_number = [random.choice(numbers) for _ in range(nr_numbers)]
    password_symbol = [random.choice(symbols) for _ in range(nr_symbols)]
    password_list = password_number + password_symbol + password_letter
    random.shuffle(password_list)

    password = "".join(password_list)
    password_enter.insert(0, f"{password}")
    pyperclip.copy(password_enter)

# ---------------------------- SAVE PASSWORD ------------------------------- #


def save():
    website = website_enter.get()
    email = email_enter.get()
    password = password_enter.get()
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="oops", message="please make sure you haven't left any field empty!")
    else:
        is_ok = messagebox.askokcancel(title=website,
                                       message=f"the data you entered is \n email: {email}\n website: {website} "
                                               f"\n password: "
                                               f"{password}\n is it okay to save?")

        if is_ok:
            with open("data.txt", "a") as user_info:
                user_info.write(f"{website} | {email}| {password}\n")
                website_enter.delete(0, END)
                password_enter.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("password generator")

canvas = Canvas(height=200, width=200)
logo_image = PhotoImage(file="lock.png")
window.config(padx=50, pady=50)
canvas.create_image(100, 100, image=logo_image)
canvas.grid(row=0, column=1)

# labels
website_label = Label(text="Website:")
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)
password_label = Label(text="Password:")
password_label.grid(row=3, column=0)
# enteries
website_enter = Entry(width=35)
website_enter.focus()
website_enter.grid(row=1, column=1, columnspan=2)
email_enter = Entry(width=35)
email_enter.insert(0, "nimo@gmail.com")
email_enter.grid(row=2, column=1, columnspan=2)
password_enter = Entry(width=21)
password_enter.grid(row=3, column=1)
# buttons

generate_button = Button(text="GeneratePassword", command=passo)
generate_button.grid(row=3, column=2)
add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=2)
window.mainloop()
