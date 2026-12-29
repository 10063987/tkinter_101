from tkinter import *

root = Tk()
root.title("Working with Text and Buttons")

myFrame = Frame(root, width=300, height=300)
myFrame.pack()

name = StringVar()

# --------------------Name-----------------------

name_label = Label(myFrame, text="Nombre:")
name_label.grid(row=0, column=0, sticky="w", padx=10, pady=10)

name_entry = Entry(myFrame, textvariable=name,  bg="#86f",  fg="#fff", justify="right")
name_entry.grid(row=0, column=1, pady=10, padx=10)

# --------------------Age-----------------------

age_label = Label(myFrame, text="Edad:")
age_label.grid(row=1, column=0, sticky="w", padx=10, pady=10)

age_entry = Entry(myFrame)
age_entry.config(fg="#fff", bg="#f9a", justify="right")
age_entry.grid(row=1, column=1, pady=10, padx=10)

# --------------------Comments-----------------------

comments_label = Label(myFrame, text="Comments:")
comments_label.grid(row=2, column=0)

comments_text = Text(myFrame, width=20, height=10)
comments_text.grid(row=2, column=1, padx=10, pady=10)

scroll_vertical = Scrollbar(myFrame, command=comments_text.yview)
scroll_vertical.grid(row=2, column=2, sticky="nsew")
comments_text.config(yscrollcommand=scroll_vertical.set)

# --------------------Submit-----------------------

def handle_submit():
    print("Submit")
    name.set("Luis")

def getName():
    print(name.get())


submit_button = Button(root,text="Submit", command=handle_submit)
submit_button.pack()

get_name = Button(root, text="Get", command=getName)
get_name.pack()

 


































root.mainloop()