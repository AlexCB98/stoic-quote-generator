from tkinter import *
import requests

def get_stoic_quote():
    response = requests.get(url='https://www.stoic-quotes.com/api/quote')
    response.raise_for_status()
    data = response.json()
    return data['text']

def get_quote():

    text = get_stoic_quote()
    canvas.itemconfig(quote_text, text=text)

start_text = get_stoic_quote()

window = Tk()
window.title("A Stoic Says...")
window.config(padx=60, pady=60, bg="#464936")

canvas = Canvas(width=440, height=540, bg="#464936", highlightthickness=0)
background_img = PhotoImage(file="background.png")
canvas.create_image(220, 270, image=background_img)
quote_text = canvas.create_text(
    220, 270,
    text=start_text,
    width=355,
    font=("Arial", 21, "bold"),
    fill="#2f3428"
)
canvas.grid(row=0, column=0)

stoic_img = PhotoImage(file="stoic.png")
stoic_button = Button(
    image=stoic_img,
    highlightthickness=0,
    borderwidth=0,
    bg="#464936",
    activebackground="#464936",
    command=get_quote
)
stoic_button.grid(row=1, column=0)


window.mainloop()
