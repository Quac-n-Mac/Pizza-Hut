import tkinter as tk
from tkinter.ttk import *

gui = tk.Tk()
gui.config(bg="lightgray")
gui.geometry("500x300")
gui.title("Pizza Hut!")

def order():
    size = opts.get()
    order_text.config(text="You ordered " + str(amounts.get()) + " " + pizza_types.get() + ", " + size + " Sized Pizza(s)")

title = tk.Label(gui, text="Welcome to Pizza Hut!",background="lightgray", font=("arial",12))

frame = tk.Frame(gui, background="lightgray")

pizza_pick_text = tk.Label(frame, text="Select your fav Pizza:", background="lightgray")
quant_text = tk.Label(frame, text="How much?", background="lightgray")
order_text = tk.Label(gui, text="You haven't ordered yet!", background="lightgray")

options= tk.StringVar()
pizza_types = Combobox(frame, textvariable=options, width=10)
pizza_types["values"]=["Plain Mozzarela", "Pepperami", "Pineapple", "Jalapenios"]

amounts = tk.IntVar()
amount = Combobox(frame, textvariable=amounts, width=10)
amount["values"]=tuple(range(8))

opts = tk.StringVar()

s = tk.Radiobutton(frame, text="S", background="lightgray", variable=opts, value="Small")
m = tk.Radiobutton(frame, text="M", background="lightgray", variable=opts, value="Medium")
l = tk.Radiobutton(frame, text="L", background="lightgray", variable=opts, value="Large")

order_button = tk.Button(gui, text="Order", background="lightgray", command=order)

title.pack(pady=15)

frame.pack()

pizza_pick_text.grid(row=1, column=1)
pizza_types.grid(row=1, column=2)

quant_text.grid(row=2, column=1)
amount.grid(row=2, column=2)

s.grid(row=1, column=3)
m.grid(row=2, column=3)
l.grid(row=3, column=3)

order_button.pack()

order_text.pack(pady=10)

gui.mainloop()