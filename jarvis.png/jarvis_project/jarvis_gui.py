from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("Jarvis AI")

img = Image.open("jarvis.png")
img = img.resize((300,300))

photo = ImageTk.PhotoImage(img)

label = Label(root, image=photo)
label.pack()

root.mainloop()