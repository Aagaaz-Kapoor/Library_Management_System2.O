from tkinter import *
from tkinter import messagebox
import mysql.connector

def issue_db(id_entry, name_entry):
    bid = id_entry.get()
    bStudentName = name_entry.get()

    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password='aagaaz',
            database='db'
        )
        cursor = db.cursor()

        print(bid, end='--')
        print(bStudentName, end='--')
        print("issue")

        # Check availability
        check_avail_query = "SELECT bid FROM books WHERE available='YES';"
        print(check_avail_query)
        cursor.execute(check_avail_query)

        available_books = [row[0] for row in cursor]
        if bid in available_books:
            # Update books table
            # updatequery = f"UPDATE books SET available='NO' WHERE bid='{bid}';"
            # print(updatequery)
            # cursor.execute(updatequery)
            # db.commit()

            updatequery = f"UPDATE books SET available='NO' WHERE bid='{bid}';"
            cursor.execute(updatequery)
            db.commit()

            # Insert into issue table
            insert_query = f"INSERT INTO issue VALUES('{bid}', '{bStudentName}');"
            print(insert_query)
            cursor.execute(insert_query)
            db.commit()

            messagebox.showinfo('Success', "Book issued Successfully")
        else:
            messagebox.showinfo("Error", "Required Book is not available")

    except Exception as e:
        messagebox.showinfo("Error", f"Cannot issue given book: {e}")

def issueBooks(parent_frame):
    # Clear existing content in the frame
    for widget in parent_frame.winfo_children():
        widget.destroy()

    Label(parent_frame, font=('arial', 30, 'bold'), text="Issue Books").grid(
        row=0, columnspan=3, pady=10)

    # Book ID input
    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Book ID:").grid(
        row=2, column=1, sticky=E)
    id_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    id_entry.grid(row=2, column=2, padx=10, pady=5)

    # Student Name input
    Label(parent_frame, font=('arial', 15, 'bold'), text="Enter Student Name:").grid(
        row=4, column=1, sticky=E)
    name_entry = Entry(parent_frame, width=20, font=('arial', 15, 'bold'))
    name_entry.grid(row=4, column=2, padx=10, pady=5)

    # Submit button
    submit_btn = Button(parent_frame, text="Submit",
                        command=lambda: issue_db(id_entry, name_entry),
                        bg="DodgerBlue2", fg="white", font=('arial', 15, 'bold'))
    submit_btn.grid(row=6, columnspan=3, pady=15)

    print("issue")
