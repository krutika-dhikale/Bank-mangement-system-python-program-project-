import tkinter as tk
from tkinter import messagebox
import json
import os


class Account:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrawn ₹{amount}")
            return True
        return False

    def to_dict(self):
        return {
            "acc_no": self.acc_no,
            "name": self.name,
            "balance": self.balance,
            "history": self.history
        }


class Bank:
    def __init__(self):
        self.accounts = {}
        self.load_data()

    def create_account(self, acc_no, name, balance):
        if acc_no in self.accounts:
            return False

        account = Account(acc_no, name, balance)
        account.history.append(
            f"Account created with ₹{balance}"
        )

        self.accounts[acc_no] = account
        self.save_data()
        return True

    def find_account(self, acc_no):
        return self.accounts.get(acc_no)

    def save_data(self):
        data = []

        for account in self.accounts.values():
            data.append(account.to_dict())

        with open("accounts.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if os.path.exists("accounts.json"):

            with open("accounts.json", "r") as file:
                data = json.load(file)

            for item in data:
                account = Account(
                    item["acc_no"],
                    item["name"],
                    item["balance"]
                )

                account.history = item["history"]

                self.accounts[item["acc_no"]] = account


class BankGUI:
    def __init__(self, root):
        self.bank = Bank()

        self.root = root
        self.root.title("Bank Management System")
        self.root.geometry("650x550")

        tk.Label(root, text="Account Number").pack()

        self.acc_entry = tk.Entry(root, width=30)
        self.acc_entry.pack()

        tk.Label(root, text="Account Holder Name").pack()

        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.pack()

        tk.Label(root, text="Amount").pack()

        self.amount_entry = tk.Entry(root, width=30)
        self.amount_entry.pack()

        tk.Button(
            root,
            text="Create Account",
            command=self.create_account
        ).pack(pady=5)

        tk.Button(
            root,
            text="Deposit",
            command=self.deposit
        ).pack(pady=5)

        tk.Button(
            root,
            text="Withdraw",
            command=self.withdraw
        ).pack(pady=5)

        tk.Button(
            root,
            text="Check Balance",
            command=self.check_balance
        ).pack(pady=5)

        tk.Button(
            root,
            text="Search Account",
            command=self.search_account
        ).pack(pady=5)

        tk.Button(
            root,
            text="View All Accounts",
            command=self.view_accounts
        ).pack(pady=5)

        self.output = tk.Text(
            root,
            height=15,
            width=70
        )

        self.output.pack(pady=10)

    def get_account(self):
        acc_no = self.acc_entry.get()

        account = self.bank.find_account(acc_no)

        if not account:
            messagebox.showerror(
                "Error",
                "Account not found!"
            )
            return None

        return account

    def create_account(self):
        try:
            acc_no = self.acc_entry.get()
            name = self.name_entry.get()

            balance = float(
                self.amount_entry.get()
            )

            if acc_no == "" or name == "":
                raise ValueError

            success = self.bank.create_account(
                acc_no,
                name,
                balance
            )

            if success:
                messagebox.showinfo(
                    "Success",
                    "Account created successfully!"
                )

            else:
                messagebox.showwarning(
                    "Warning",
                    "Account already exists!"
                )

        except:
            messagebox.showerror(
                "Error",
                "Enter valid details!"
            )

    def deposit(self):
        try:
            account = self.get_account()

            if account:
                amount = float(
                    self.amount_entry.get()
                )

                account.deposit(amount)

                self.bank.save_data()

                messagebox.showinfo(
                    "Success",
                    "Money deposited successfully!"
                )

        except:
            messagebox.showerror(
                "Error",
                "Invalid amount!"
            )

    def withdraw(self):
        try:
            account = self.get_account()

            if account:
                amount = float(
                    self.amount_entry.get()
                )

                if account.withdraw(amount):
                    self.bank.save_data()

                    messagebox.showinfo(
                        "Success",
                        "Withdrawal successful!"
                    )

                else:
                    messagebox.showerror(
                        "Error",
                        "Insufficient balance!"
                    )

        except:
            messagebox.showerror(
                "Error",
                "Invalid amount!"
            )

    def check_balance(self):
        account = self.get_account()

        if account:
            messagebox.showinfo(
                "Balance",
                f"Current Balance: ₹{account.balance}"
            )

    def search_account(self):
        account = self.get_account()

        if account:
            self.output.delete("1.0", tk.END)

            self.output.insert(
                tk.END,
                f"Account Number: {account.acc_no}\n"
            )

            self.output.insert(
                tk.END,
                f"Name: {account.name}\n"
            )

            self.output.insert(
                tk.END,
                f"Balance: ₹{account.balance}\n\n"
            )

            self.output.insert(
                tk.END,
                "Transaction History:\n"
            )

            for transaction in account.history:
                self.output.insert(
                    tk.END,
                    f"- {transaction}\n"
                )

    def view_accounts(self):
        self.output.delete("1.0", tk.END)

        if not self.bank.accounts:
            self.output.insert(
                tk.END,
                "No accounts available."
            )

            return

        for account in self.bank.accounts.values():
            self.output.insert(
                tk.END,
                f"{account.acc_no} | "
                f"{account.name} | "
                f"₹{account.balance}\n"
            )


root = tk.Tk()

app = BankGUI(root)

root.mainloop()