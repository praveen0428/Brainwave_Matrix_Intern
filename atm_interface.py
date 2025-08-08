import tkinter as tk
from tkinter import messagebox, simpledialog

# Account storage
accounts = {
    "1234": {"name": "Praveen", "pin": "1502", "balance": 5000}
}

# Functions
def create_account():
    acc_no = simpledialog.askstring("Create Account", "Enter a new account number:")
    if not acc_no:
        return
    if acc_no in accounts:
        messagebox.showerror("Error", "Account number already exists!")
        return
    name = simpledialog.askstring("Create Account", "Enter your name:")
    pin = simpledialog.askstring("Create Account", "Set a 4-digit PIN:")
    accounts[acc_no] = {"name": name, "pin": pin, "balance": 0}
    messagebox.showinfo("Success", f"Account created successfully for {name}")

def login():
    acc_no = simpledialog.askstring("Login", "Enter your account number:")
    pin = simpledialog.askstring("Login", "Enter your PIN:")
    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        atm_screen(acc_no)
    else:
        messagebox.showerror("Error", "Invalid account number or PIN")

def atm_screen(user):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="State Bank of India ATM", font=("Arial", 18, "bold"), fg="yellow", bg="blue").pack(pady=10)
    tk.Label(root, text=f"Welcome, {accounts[user]['name']}", font=("Arial", 14)).pack(pady=5)

    buttons = [
        ("Banking", lambda: banking_menu(user)),
        ("Mini Statement", lambda: mini_statement(user)),
        ("Balance Inquiry", lambda: balance_inquiry(user)),
        ("Registration", lambda: registration(user)),
        ("Transfer", lambda: transfer(user)),
        ("Quick Cash", lambda: quick_cash(user)),
        ("PIN Generation", lambda: pin_generation(user)),
        ("Exit", root.quit)
    ]

    for text, cmd in buttons:
        tk.Button(root, text=text, width=20, height=2, command=cmd, bg="yellow").pack(pady=3)

def banking_menu(user):
    choice = simpledialog.askstring("Banking", "Enter 1 for Withdrawal, 2 for Deposit:")
    if choice == "1":
        amount = simpledialog.askfloat("Withdrawal", "Enter amount:")
        if amount <= accounts[user]["balance"]:
            accounts[user]["balance"] -= amount
            messagebox.showinfo("Success", f"₹{amount} withdrawn successfully!")
        else:
            messagebox.showerror("Error", "Insufficient balance!")
    elif choice == "2":
        amount = simpledialog.askfloat("Deposit", "Enter amount:")
        accounts[user]["balance"] += amount
        messagebox.showinfo("Success", f"₹{amount} deposited successfully!")

def mini_statement(user):
    messagebox.showinfo("Mini Statement", f"Name: {accounts[user]['name']}\nBalance: ₹{accounts[user]['balance']}")

def balance_inquiry(user):
    messagebox.showinfo("Balance Inquiry", f"Current Balance: ₹{accounts[user]['balance']}")

def registration(user):
    messagebox.showinfo("Registration", "Registration service selected.")

def transfer(user):
    receiver = simpledialog.askstring("Transfer", "Enter receiver account number:")
    amount = simpledialog.askfloat("Transfer", "Enter amount to transfer:")
    if receiver in accounts:
        if amount <= accounts[user]["balance"]:
            accounts[user]["balance"] -= amount
            accounts[receiver]["balance"] += amount
            messagebox.showinfo("Success", f"₹{amount} transferred to {accounts[receiver]['name']}")
        else:
            messagebox.showerror("Error", "Insufficient balance!")
    else:
        messagebox.showerror("Error", "Receiver account not found!")

def quick_cash(user):
    amount = 1000
    if accounts[user]["balance"] >= amount:
        accounts[user]["balance"] -= amount
        messagebox.showinfo("Success", "Quick Cash ₹1000 withdrawn!")
    else:
        messagebox.showerror("Error", "Insufficient balance!")

def pin_generation(user):
    new_pin = simpledialog.askstring("PIN Generation", "Enter new 4-digit PIN:")
    accounts[user]["pin"] = new_pin
    messagebox.showinfo("Success", "PIN updated successfully!")

# Main window
root = tk.Tk()
root.title("SBI ATM Interface")
root.geometry("400x500")
root.configure(bg="blue")

tk.Label(root, text="SBI ATM Simulation", font=("Arial", 18, "bold"), fg="yellow", bg="blue").pack(pady=10)

tk.Button(root, text="Login to Account", width=20, height=2, command=login, bg="yellow").pack(pady=5)
tk.Button(root, text="Create New Account", width=20, height=2, command=create_account, bg="yellow").pack(pady=5)
tk.Button(root, text="Exit", width=20, height=2, command=root.quit, bg="yellow").pack(pady=5)

root.mainloop()
