#importing
import mysql.connector
import tkinter as tk
from tkinter import messagebox
import os


#MYSQL database
password = os.getenv("MYSQL_PASSWORD")
if not password:
    raise ValueError("ERROR! Database password is not set in the environment")

else:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="mydb"
    )
    cursor = conn.cursor()

#create a table in database
    cursor.execute(
    "CREATE TABLE IF NOT EXISTS users( "
    "id INT AUTO_INCREMENT PRIMARY KEY," \
    "name VARCHAR(100)," \
    "age INT)"
    )

      

#----------function to take user input-------------------
def save_data():
    name = name_entry.get()
    age = age_entry.get()

#inserting user input into database in the form of tables
    try:
        if not age.isdigit():
            messagebox.showerror("Error", "Age must be a number!")
            return
        if not name.isalpha():
            messagebox.showerror("Error", "Invalid name!")
        else:
            cursor.execute(
            "INSERT INTO users (name,age)"
            "VALUES (%s, %s)",(name,age)
        )
            conn.commit()
            messagebox.showinfo("Success", "Data successfully saved!")

            name_entry.delete(0, tk.END)
            age_entry.delete(0, tk.END)


    except Exception as e:
        messagebox.showerror("Error!",str(e))


#-----------function to search using name provided by the user----------------
def find_name():
    search_name = search_entry.get()
    result_box.delete(0, tk.END)

    # result_box.delete(0,tk.END)
    cursor.execute(
    "SELECT * FROM users" 
    " WHERE name = %s",(search_name,)
    )
    results = cursor.fetchall()
    search_entry.delete(0, tk.END)
    

    if results:
        for row in results:
            result_box.insert(tk.END, f"ID: {row[0]}, name: {row[1]}, age: {row[2]}")
    else:
        result_box.insert(tk.END,"No results found")



#tkinter
root=tk.Tk()
root.title("Python User Database Application")
root.geometry("700x500")
root.config(background="#B298E7")

tk.Label(root, text="Enter your name: ", font=("Arial", 12), background="#B298E7").pack(pady=20)
name_entry = tk.Entry(root)
name_entry.pack(pady=0)

tk.Label(root, text="Enter your age:", font=("Arial", 12), background="#B298E7").pack(pady=20)
age_entry = tk.Entry(root)
age_entry.pack(pady=0)

btn = tk.Button(root, text="Save", command=save_data, background="#6C3483", foreground="white", font=("Arial", 12,"bold"))
btn.pack(pady=10)

tk.Label(root, text="Search by entering your name:", font=("Arial", 12), background="#B298E7").pack(pady=20)
search_entry = tk.Entry(root)
search_entry.pack(pady=0)

btn = tk.Button(root, text="Search", command=find_name, background="#6C3483", foreground="white", font=("arial", 12,"bold"))
btn.pack(pady=10) 

result_box = tk.Listbox(root, width=50)
result_box.pack(pady=20)



root.mainloop()
cursor.close()
conn.close() 
