from tkinter import *
from tkinter import messagebox
import mysql.connector

def add_db(bid_entry, title_entry, author_entry):
    bid = bid_entry.get()
    btitle = title_entry.get()
    bauthor = author_entry.get()

    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="aagaaz",
            database="db"
        )
        cursor = db.cursor()

        sqlquery = f"INSERT INTO books VALUES ('{bid}', '{btitle}', '{bauthor}', 'YES');"
        print(sqlquery)

        cursor.execute(sqlquery)
        db.commit()
        messagebox.showinfo('Success', "Book added successfully")
    except Exception as e:
        messagebox.showinfo("Error", f"Cannot add book to database: {e}")

def addBooks(parent_frame):
    # Clear previous widgets in parent frame
    for widget in parent_frame.winfo_children():
        widget.destroy()

    Label(parent_frame, font=('arial', 30, 'bold'), text="Add Books").grid(row=0, columnspan=3, pady=10)

    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Book ID:").grid(row=2, column=1, sticky=E)
    bid_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    bid_entry.grid(row=2, column=2)

    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Title:").grid(row=4, column=1, sticky=E)
    title_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    title_entry.grid(row=4, column=2)

    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Author:").grid(row=6, column=1, sticky=E)
    author_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    author_entry.grid(row=6, column=2)

    submitbtn = Button(
        parent_frame,
        text="Submit",
        command=lambda: add_db(bid_entry, title_entry, author_entry),
        bg="DodgerBlue2",
        fg="white",
        font=('arial', 15, 'bold')
    )
    submitbtn.grid(row=8, columnspan=3, pady=15)
