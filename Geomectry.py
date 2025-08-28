from tkinter import *

window = Tk()
window.title("Tkinter Sample Window")
window.geometry('300x300')

greeting = Label(text = "Hello User", bg= "black", fg= "white")
button = Button(text="Click Me", bg="black", fg="white")
entry = Entry(bg="yellow", fg=" blue", width=50)

greeting.pack()
button.pack()
entry.pack()


frame = Frame(master=window, relief=RIDGE, borderwidth=5)
frame.pack()
label = Label(master=frame, text="This is a Sample frame")
label.pack()

textbox = Text(fg="green", bg="yellow")
textbox.pack()