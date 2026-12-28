"""
basic options for Entry -> variable_name = Entry(parent_widget, options)
Text        -   Text for label
Anchor      -   default = center, position of the text
bg          -   background color
Bitmap      -   bit map as graphic
bd          -   border width
Font        -   font family
fg          -   font color
Width       -   width in character
Height      -   height in character
Image       -   Image instead of text
justify     -   justify text
"""
from tkinter import *

root = Tk()
root.title("Working with entries")

myFrame = Frame(root, width=300, height=300)
myFrame.pack()

# ------------ Grid --------------

#       0       1       2
# 0   [-----]|[-----]|[-----]
# 1   [-----]|[-----]|[-----]
# 2   [-----]|[-----]|[-----]



name_label = Label(myFrame, text="Nombre:")
# We can place them based on pixels or based on grid position
# name.place(x=100, y=100)
name_label.grid(row=0, column=0, sticky="w", padx=10, pady=10)

# name = Entry(root)
name_entry = Entry(myFrame,  bg="#86f",  fg="#fff", justify="right")
# name.pack()
# name.place(x=100, y =100)
name_entry.grid(row=0, column=1, pady=10, padx=10)

# -------------------------------------------

age_label = Label(myFrame, text="Edad")
age_label.grid(row=1, column=0, sticky="w", padx=10, pady=10)
age_entry = Entry(myFrame)
age_entry.config(fg="#fff", bg="#f9a", justify="right", show="*") # show=* can be used on password fields
age_entry.grid(row=1, column=1, pady=10, padx=10) # We can assign some padding vertically or horizontally


# -------------------------------------------



 


































root.mainloop()