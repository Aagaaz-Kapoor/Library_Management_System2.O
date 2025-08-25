from tkinter import *
from tkinter import messagebox
import mysql.connector

def return_db(id_entry):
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
        print("return")

        check_query = "SELECT bid FROM books WHERE available='NO';"
        print(check_query)
        cursor.execute(check_query)

        books_issued = [row[0] for row in cursor]
        if bid in books_issued:
            update_query = f"UPDATE books SET available='YES' WHERE bid='{bid}';"

            print(update_query)
            cursor.execute(update_query)
            db.commit()

            delete_issue = f"DELETE FROM issue WHERE bid='{bid}';"
            print(delete_issue)
            cursor.execute(delete_issue)
            db.commit()

            messagebox.showinfo('Success', "Book returned successfully")
        else:
            messagebox.showinfo("Error", "Invalid Book ID or book already returned")

    except Exception as e:
        messagebox.showinfo("Error", f"Cannot return the book: {e}")

def returnBooks(parent_frame):
    # Clear the parent frame before loading new widgets
    for widget in parent_frame.winfo_children():
        widget.destroy()

    Label(parent_frame, font=('arial', 30, 'bold'), text="Return Books").grid(
        row=0, columnspan=3, pady=10)

    # Book ID input
    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Book ID:").grid(
        row=2, column=1, sticky=E)
    id_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    id_entry.grid(row=2, column=2, padx=10, pady=5)

    # Submit button
    submitbtn = Button(parent_frame,
                       text="Submit",
                       command=lambda: return_db(id_entry),
                       bg="DodgerBlue2", fg="white",
                       font=('arial', 15, 'bold'))
    submitbtn.grid(row=4, columnspan=3, pady=15)

    print("return")
