import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("4 Page Navigation Activity")
root.geometry("500x400")

# -------------------------
# STATIC LOGIN CREDENTIALS
# -------------------------
STATIC_USERNAME = "admin"
STATIC_PASSWORD = "1234"

# -------------------------
# NAVIGATION FUNCTION
# -------------------------
def show_frame(frame):
    frame.tkraise()

# ==================================================
# PAGE 1 - LOGIN
# ==================================================
page1 = tk.Frame(root)
page1.grid(row=0, column=0, sticky="nsew")

tk.Label(page1, text="LOGIN", font=("Arial", 16)).pack(pady=10)

tk.Label(page1, text="Username").pack()
login_username = tk.Entry(page1)
login_username.pack()

tk.Label(page1, text="Password").pack()
login_password = tk.Entry(page1, show="*")
login_password.pack()

def check_login():
    if (login_username.get() == STATIC_USERNAME and
        login_password.get() == STATIC_PASSWORD):
        show_frame(page3)
    else:
        messagebox.showerror("Error", "Invalid Credentials")

tk.Button(page1, text="Login", command=check_login).pack(pady=10)
tk.Button(page1, text="Go to Registration",
          command=lambda: show_frame(page2)).pack()

# ==================================================
# PAGE 2 - REGISTRATION
# ==================================================
page2 = tk.Frame(root)
page2.grid(row=0, column=0, sticky="nsew")

tk.Label(page2, text="REGISTRATION", font=("Arial", 16)).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(page2, text="First Name").grid(row=1, column=0)
fname_entry = tk.Entry(page2)
fname_entry.grid(row=1, column=1)

tk.Label(page2, text="Last Name").grid(row=2, column=0)
lname_entry = tk.Entry(page2)
lname_entry.grid(row=2, column=1)

tk.Label(page2, text="Password").grid(row=3, column=0)
reg_pass = tk.Entry(page2, show="*")
reg_pass.grid(row=3, column=1)

tk.Label(page2, text="Confirm Password").grid(row=4, column=0)
confirm_pass = tk.Entry(page2, show="*")
confirm_pass.grid(row=4, column=1)

tk.Label(page2, text="Birthdate").grid(row=5, column=0)
birth_entry = tk.Entry(page2)
birth_entry.grid(row=5, column=1)

tk.Label(page2, text="Gender").grid(row=6, column=0)
gender_entry = tk.Entry(page2)
gender_entry.grid(row=6, column=1)

def register():
    if (fname_entry.get() == "" or
        lname_entry.get() == "" or
        reg_pass.get() == "" or
        confirm_pass.get() == "" or
        birth_entry.get() == "" or
        gender_entry.get() == ""):

        messagebox.showerror("Error", "All fields are required")
        return

    if reg_pass.get() != confirm_pass.get():
        messagebox.showerror("Error", "Passwords do not match")
        return

    # DISPLAY ALL DETAILS
    summary_label.config(
        text=f"First Name: {fname_entry.get()}\n"
             f"Last Name: {lname_entry.get()}\n"
             f"Password: {reg_pass.get()}\n"
             f"Confirm Password: {confirm_pass.get()}\n"
             f"Birthdate: {birth_entry.get()}\n"
             f"Gender: {gender_entry.get()}"
    )

    show_frame(page4)

tk.Button(page2, text="Register", command=register).grid(row=7, column=0, columnspan=2, pady=10)
tk.Button(page2, text="Back to Login",
          command=lambda: show_frame(page1)).grid(row=8, column=0, columnspan=2)

# ==================================================
# PAGE 3 - LOGIN SUCCESS PAGE
# ==================================================
page3 = tk.Frame(root)
page3.grid(row=0, column=0, sticky="nsew")

tk.Label(page3, text="WELCOME!", font=("Arial", 18)).pack(pady=20)
tk.Label(page3, text="Login Successful").pack()

tk.Button(page3, text="Logout",
          command=lambda: show_frame(page1)).pack(pady=10)

# ==================================================
# PAGE 4 - REGISTRATION SUMMARY
# ==================================================
page4 = tk.Frame(root)
page4.grid(row=0, column=0, sticky="nsew")

tk.Label(page4, text="REGISTRATION SUMMARY", font=("Arial", 16)).pack(pady=10)

summary_label = tk.Label(page4, text="")
summary_label.pack(pady=10)

tk.Button(page4, text="Back to Login",
          command=lambda: show_frame(page1)).pack()

# Start at login page
show_frame(page1)

root.mainloop()