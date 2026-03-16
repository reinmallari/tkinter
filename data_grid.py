import tkinter as tk

root = tk.Tk()
root.title("Multi Page Form Demo")
root.geometry("400x300")

def submitBtn():
    fname = first_name_entry.get()
    lname = second_name_entry.get()
    age = age_entry.get()
    display_label.config(text=f"{fname} {lname} {age}")
    showFrame(page2)

def showFrame(frame):
    frame.tkraise()

# ============================
# PAGE 1 
# ============================
page1 = tk.Frame(root)
page1.grid(row=0, column=0, sticky="nsew")

tk.Label(page1, text="Registration Form").grid(row=0,column=1, pady=10)

# First Name
tk.Label(page1, text="First Name").grid(row=1,column=0,pady=10)
first_name_entry = tk.Entry(page1)
first_name_entry.grid(row=1,column=1,pady=10)
#End First Name

# Last Name
tk.Label(page1, text="lAST Name").grid(row=2,column=0,pady=10)
second_name_entry = tk.Entry(page1)
second_name_entry.grid(row=2,column=1,pady=10)
#End last Name

# AGE
tk.Label(page1, text="lAST Name").grid(row=3,column=0,pady=10)
age_entry = tk.Entry(page1)
age_entry.grid(row=3,column=1,pady=10)
#End AGE

# Button Submit
tk.Button(page1,text="Submit Button", command=submitBtn).grid(row=4,column=0,pady=10)
#End Button Submit
# End Page 1

# Page 2
page2 = tk.Frame(root)
page2.grid(row=0, column=0, sticky="nsew")
tk.Label(page2, text="Enter Information from Page 1").pack(pady=10)
display_label = tk.Label(page2,text="")
display_label.pack(pady=10)
tk.Button(page2,text="Back", command=lambda:showFrame(page1)).pack(pady=10)
#End page 2

showFrame(page1)
root.mainloop()