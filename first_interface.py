print("El archivo se está ejecutando")
from tkinter import *

root = Tk()
root.withdraw()

root.title("Test window")
root.geometry("300x300")
root.resizable(0,0)
root.iconbitmap("mascara.ico")

root.config(bg="#f93")

root.mainloop()
print("La ventana se ha cerrado")
