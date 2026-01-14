from tkinter import *

window = Tk()
window.title('Tkinter Sample Window')
window.geometry('300x300')

greeting = Label(window, text="Hello User", fg='black', bg='white')
greeting.pack()

button = Button(window, text="Click me", bg='black', fg='white')
button.pack()

entry = Entry(window, fg="yellow", bg="blue", width=30)
entry.pack()

frame = Frame(window, relief=RAISED, borderwidth=5)
frame.pack()

label = Label(frame, text='Sample Frame')
label.pack()

textbox = Text(window, fg='green', bg='yellow', height=5, width=30)
textbox.pack()

window.mainloop()