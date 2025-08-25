from tkinter import *
from tkinter import messagebox
import mysql.connector

def delete_db(id_entry):
    bid = id_entry.get()

    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password='aagaaz',
            database='db'
        )
        cursor = db.cursor()

        print(bid, end='--')
        print("delete")

        sqlquery = f"DELETE FROM books WHERE bid='{bid}';"
        print(sqlquery)

        cursor.execute(sqlquery)
        db.commit()

        if cursor.rowcount == 0:
            messagebox.showinfo("Error", "Book with given ID does not exist")
        else:
            messagebox.showinfo('Success', "Book deleted successfully")

    except Exception as e:
        messagebox.showinfo("Error", f"Cannot delete book: {e}")

def deleteBooks(parent_frame):
    # Clear previous widgets in parent frame
    for widget in parent_frame.winfo_children():
        widget.destroy()

    Label(parent_frame, font=('arial', 30, 'bold'), text="Delete Books").grid(row=0, columnspan=3, pady=10)

    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Book ID:").grid(row=2, column=1, sticky=E)
    id_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    id_entry.grid(row=2, column=2, padx=10, pady=10)

    submitbtn = Button(parent_frame,
                       text="Submit",
                       command=lambda: delete_db(id_entry),
                       bg="DodgerBlue2",
                       fg="white",
                       font=('arial', 15, 'bold'))
    submitbtn.grid(row=4, columnspan=3, pady=15)
