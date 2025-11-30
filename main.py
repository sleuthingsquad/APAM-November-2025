# Password Manager
from tkinter import *
from tkinter import messagebox
import random
import json

# password generator


# Password Generator Project
def give_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    for char in range(nr_letters):
      password_list.append(random.choice(letters))

    for char in range(nr_symbols):
      password_list += random.choice(symbols)

    for char in range(nr_numbers):
      password_list += random.choice(numbers)

    random.shuffle(password_list)

    password = ""
    for char in password_list:
      password += char

    their_password.insert(0, password)

# saving the password


def save_password():
    website = site_name.get()
    email = user_name.get()
    password = their_password.get()

    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(message="Please don't leave any fields empty.", title="Oops!")
    else:

        is_ok = messagebox.askokcancel(title="Website", message=f"These are the details you entered:\n Website: {website}\n e-mai: {email}\n Password: {password}\nIs it okay to save?")

        if is_ok:
            with open("data.json", 'r') as data_file:
                data = json.load(data_file)
                data.update(new_data)
            with open("data.json", 'w') as data_file:
                json.dump(data, data_file, indent=4)

            site_name.delete(0, END)
            their_password.delete(0, END)

            site_name.focus()
            messagebox.showinfo(title="Password saved", message="Your password has been saved successfully!")

# Finding password


def find_password():
    website_name = site_name.get()
    try:
        with open("data.json", 'r') as data_file:
            all_data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="The file with the data does not exist.")
    else:
        if website_name in all_data:
            wanted_email = all_data[website_name]["email"]
            wanted_password = all_data[website_name]["password"]

            messagebox.showinfo(title=website_name, message=f"Here are the details for {website_name}.\n E-mail: {wanted_email}\n Password: {wanted_password}")
        else:
            messagebox.showinfo(title=website_name, message="You do not have a password saved for this website")

# GUI


window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200, highlightthickness=0)
my_logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=my_logo)
canvas.grid(row=1, column=2)

# the labels
site_label = Label(text="Website:")
site_label.grid(row=2, column=1)

name_label = Label(text="Email/Username:")
name_label.grid(row=3, column=1)

password_label = Label(text="Password:")
password_label.grid(row=4, column=1)

# entries

site_name = Entry(width=35)
site_name.grid(row=2, column=2, columnspan=1, sticky='ew')
site_name.focus()

user_name = Entry(width=35)
user_name.grid(row=3, column=2, columnspan=2, sticky='ew')
user_name.insert(0, "default@mail.com")

their_password = Entry(width=21)
their_password.grid(row=4, column=2, sticky='ew')

# buttons

add_button = Button(width=36, text="Add", command=save_password)
add_button.grid(row=5, column=2, columnspan=2, sticky='EW')

make_password = Button(text="Generate Password", command=give_password)
make_password.grid(row=4, column=3, sticky='w')

search = Button(text="Search", command=find_password)
search.grid(column=3, row=2, sticky='EW')

window.mainloop()
