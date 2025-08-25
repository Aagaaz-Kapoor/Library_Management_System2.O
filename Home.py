from tkinter import *
import mysql.connector

from add import addBooks
from delete import deleteBooks
from issue import issueBooks
from Return import returnBooks
from view import viewBooks

# Database setup
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aagaaz",
    database="db"
)
cursor = db.cursor()

# Main window
window = Tk()
window.title("Kapoor & Sons Library Management System")

# Top greeting label
greet = Label(window, font=('arial', 30, 'bold'), text="Welcome to Kapoor's Library!")
greet.grid(row=0, columnspan=3, pady=10)

# Shared content frame (one for all operations)
main_frame = Frame(window)
main_frame.grid(row=14, column=0, columnspan=3, pady=10)

# Hide previous frame content
def show_frame(func):
    for widget in main_frame.winfo_children():
        widget.destroy()
    func(main_frame)

# Buttons
addbtn = Button(window, text="Add Books", command=lambda: show_frame(addBooks),
                bg="DodgerBlue2", fg="white", font=('arial', 20, 'bold'))
addbtn.grid(row=2, columnspan=3, pady=5)

deletebtn = Button(window, text="Delete Books", command=lambda: show_frame(deleteBooks),
                   bg="DodgerBlue2", fg="white", font=('arial', 20, 'bold'))
deletebtn.grid(row=3, columnspan=3, pady=5)

issuebtn = Button(window, text="Issue Books", command=lambda: show_frame(issueBooks),
                  bg="DodgerBlue2", fg="white", font=('arial', 20, 'bold'))
issuebtn.grid(row=4, columnspan=3, pady=5)

returnbtn = Button(window, text="Return Books", command=lambda: show_frame(returnBooks),
                   bg="DodgerBlue2", fg="white", font=('arial', 20, 'bold'))
returnbtn.grid(row=5, columnspan=3, pady=5)

viewbtn = Button(window, text="View Books", command=lambda: show_frame(viewBooks),
                 bg="DodgerBlue2", fg="white", font=('arial', 20, 'bold'))
viewbtn.grid(row=6, columnspan=3, pady=5)

# Footer label
footer = Label(window, font=('arial', 15, 'bold'), text="Thank you")
footer.grid(row=7, columnspan=3, pady=10)

window.mainloop()
