from tkinter import *
import random
import string

root = Tk()
root.title("Password Generator")

def generate():
    chars = string.ascii_letters + string.digits
    password = ""

    for i in range(8):
        password += random.choice(chars)

    label.config(text=password)

Button(root, text="Generate Password", command=generate).pack()

label = Label(root, text="", font=("Arial", 20))
label.pack()

root.mainloop()