from tkinter import *
from tkinter import messagebox
import mysql.connector

def viewBooks(parent_frame):
    # Clear existing widgets in frame
    for widget in parent_frame.winfo_children():
        widget.destroy()

    Label(parent_frame, font=('arial', 30, 'bold'), text="View Books").grid(row=0, columnspan=4, pady=10)

    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password='aagaaz',
            database='db'
        )
        cursor = db.cursor()
        sqlquery = "SELECT * FROM books WHERE available='YES';"

        print(sqlquery)

        cursor.execute(sqlquery)

        # Table headers
        L = Label(parent_frame, font=('arial', 15, 'bold'),
                  text="%-10s%-20s%-20s%-20s" % ('BID', 'Title', 'Author', 'Available'))
        L.grid(row=1, columnspan=4, sticky=W)

        # Separator
        L = Label(parent_frame, font=('arial', 15), text="-" * 70)
        L.grid(row=2, columnspan=4, sticky=W)

        # Table content
        x = 4
        for row in cursor:
            text = "%-10s%-20s%-20s%-20s" % (row[0], row[1], row[2], row[3])
            L = Label(parent_frame, font=('arial', 14), text=text)
            L.grid(row=x, columnspan=4, sticky=W, pady=2)
            x += 1

    except Exception as e:
        messagebox.showinfo("Error", f"Cannot fetch data: {e}")
        print("viewBooks: error occurred")

    print("view")
