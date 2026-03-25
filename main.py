from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
def focus_email(event):
    username_email_entry.focus()
    username_email_entry.icursor(0)
def focus_password(event):
    password_entry.focus()
    password_entry.icursor(0)



# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_letters = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_numbers = [random.choice(numbers) for _ in range(random.randint(2, 4))]
    password_symbols = [random.choice(symbols) for _ in range(random.randint(2, 4))]


    password_list= password_letters + password_numbers + password_symbols
    random.shuffle(password_list)

    password = "".join(password_list)

    print(f"Your password is: {password}")
    password_entry.insert(0 , password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    website = website_entry.get()
    user = username_email_entry.get()
    password = password_entry.get()
    new_dict = {
        website : {
            "email":user,
            "password":password
            }
        }
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title= "Left" , message = f"You left something")
    else:
        is_ok =messagebox.askokcancel(title = "Notification" , message = f"This is the information that u enter website:{website}  | emil :{user} | password: {password}")
        if is_ok:
            try:
                with open("Data.json", "r") as file:
                    data = json.load(file)
            except (FileNotFoundError, json.JSONDecodeError):
                data = {}  # start with empty dict if file is missing or empty


            data.update(new_dict)

            with open("Data.json" , "w") as file:
                    json.dump(data,file, indent=4)
            
            website_entry.delete(0 , END)
            username_email_entry.delete(0 , END)
            username_email_entry.insert(0, "@gmail.com")
            password_entry.delete(0 , END)
# ---------------------------- Search button ------------------------------- #
def search():
    website = website_entry.get()

    try:
        with open("Data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No data file found")
        return

    if website in data:
        email = data[website]["email"]
        password = data[website]["password"]

        username_email_entry.delete(0, END)
        username_email_entry.insert(0, email)

        password_entry.delete(0, END)
        password_entry.insert(0, password)

        pyperclip.copy(password)
    else:
        messagebox.showinfo(title="Not found", message="No details for this website")


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("App to Focus")
window.config(padx=30 , pady=30, bg="gray")

canvas = Canvas(width=200 , height=200 , bg = "gray" , highlightthickness=0)
image = PhotoImage(file = "logo.png")
canvas.create_image(100 ,100, image = image )
canvas.grid(column=2 , row = 0)

website = Label(text = "Website:" , font=("arial" , 12 , "bold"), fg = "black" ,bg="yellow", highlightthickness=0)
website.grid(column=1 , row = 1)

website_entry = Entry(width=26 , bg = "yellow" , highlightthickness=1)
website_entry.bind("<Return>", focus_email)
website_entry.focus()
website_entry.grid(column=2, row=1 , )


username_email_label = Label(text = "Email/Username:" , font=("arial" , 12 , "bold"), fg = "black" ,bg="yellow", highlightthickness=0)
username_email_label .grid(column=1 , row = 2)

username_email_entry = Entry(width=26 , bg="yellow" , highlightthickness=1)
username_email_entry.bind("<Return>", focus_password)
username_email_entry.insert(0, "@gmail.com")
username_email_entry.icursor(0)
username_email_entry.grid(column=2, row=2 , columnspan=1)


passwrod_label = Label(text = "Password:" , font=("arial" , 12 , "bold"), fg = "black" ,bg="yellow", highlightthickness=0)
passwrod_label.grid(column=1 , row = 3)

password_entry =Entry(width=26, bg = "yellow" , highlightthickness=1)
password_entry.grid(column=2 , row=3)

search_button = Button(text = "Search" , font=("arial" , 12 , "bold"), fg = "black" ,bg="yellow", highlightthickness=0 , command = search)
search_button.grid(column = 3 , row = 1)

gen_button = Button(text = "Generate" , font=("arial" , 12 , "bold"), fg = "black" ,bg="yellow", highlightthickness=0 , command = generate_password)
gen_button.grid(column = 3 , row = 3)

add_button = Button(width = 28 ,text = "ADD" , font=("arial" , 12 , "bold"), fg = "black" ,bg="yellow", highlightthickness=0 , command = save_password)
add_button.grid(column = 2 , row = 4 , columnspan=2)

window.mainloop()