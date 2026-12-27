print("El archivo se está ejecutando")
from tkinter import *

root = Tk()
# root.withdraw()

root.title("Test window")
# root.geometry("300x300") # There's no need for size
# root.resizable(0,0)
root.iconbitmap("mascara.ico")

root.config(bg="#f93")

myFrame = Frame()
myFrame.pack()

myFrame.config(cursor="pirate")
# myFrame.config(bd=5) # give the frame a border of 5 pixels
# myFrame.config(relief="groove") # give the frame a groove-styled border
# myFrame.config(relief="sunken") # give the frame a sunken-styled border
# myFrame.pack(anchor="se") # anchor the frame to southeast side of the root window
# myFrame.pack(fill="y", expand=True) # expand the frame vertically across the root window
myFrame.config(width="300", height="300") # The root element adapts to the frame/child widget
myFrame.config(bg="#8a1")

 
















root.mainloop()
print("La ventana se ha cerrado")
