from tkinter import *

root = Tk()
root.title("Label")

myFrame = Frame(root, width=300, height=300)
myFrame.pack()

myImage=PhotoImage(file="mascara.png")

"""
basic options for Label -> variable_name = Label(parent_widget, options)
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

# myLabel = Label(myFrame, text="This is a label")
# myLabel.place(x=10, y=10)

# Label(myFrame, text="This is a label", bg="#86f",  fg="#fff", font=("Comic Sans MS", 18) ).place(x=10, y=10)

Label(myFrame, image=myImage ).place(x=10, y=10)



















root.mainloop()