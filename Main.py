from tkinter import *
from tkinter import messagebox


class Account:
    def __init__(self, account, id, name, address, phonenum, password, balance):
        self.AccountNum = account
        self.Id = id
        self.Name = name
        self.Address = address
        self.PhoneNum = phonenum
        self.PassWord = password
        self.balance = balance
        self.Transactions = []

    def Deposit(self, value):
        if value > 0:
            self.balance += value
            self.Transactions.append(f"Deposited: {value}")
            return True
        return False

    def WithDraw(self, value):
        if 0 < value <= self.balance:
            self.balance -= value
            self.Transactions.append(f"Withdrew: {value}")
            return True
        return False

    def Display_Data(self):
        return [
            f"Account Number: {self.AccountNum}\nAccount ID: {self.Id}\nClient Name: {self.Name}\nClient Address: {self.Address}\nClient Phone Number: {self.PhoneNum}\nBalance: {self.balance}"
        ]

    def Check_Balance(self):
        return self.balance

    def Show_Transactions(self):
        return "\n------------------------------\n".join(self.Transactions)


class Teller:
    def __init__(self, teller_id, password, Name):
        self.TellerID = teller_id
        self.Password = password
        self.name = Name


class Bank:
    def __init__(self):
        self.Accounts = [
            Account(123, 1, 'Mahdy', 'Giza', '01156735554', '123', 1000)
        ]
        self.Tellers = [
            Teller("123", "123", "Fox")
        ]

    def CreateAcc(self, Acc_number, id, name, address, phonenum, password, balance):
        for acc in self.Accounts:
            if Acc_number == acc.AccountNum:
                return messagebox.showerror('Error', 'Account Number already exists')
        else:
            self.Accounts.append(Account(Acc_number, id, name, address, phonenum, password, balance))
            messagebox.showinfo('Create Account', 'Create Account Done Successfully')

    def Add_Loan(self, account_num, loan_amount):
        for acc in self.Accounts:
            if acc.AccountNum == account_num:
                acc.Deposit(loan_amount)
                return messagebox.showinfo('Success', f'Loan of {loan_amount} added to account {account_num}.')
        return messagebox.showerror('Error', 'Account not found.')

    def Search_Client(self, search_value):
        for acc in self.Accounts:
            if str(search_value) in [str(acc.AccountNum), str(acc.PhoneNum), str(acc.Id)]:
                return acc
        return None


class BankGUI(Tk):
    def __init__(self):
        super().__init__()
        self.configure(bg="black")
        self.login = None
        self.bank = Bank()
        self.current_account = None
        self.Welcome_Page()
        self.mainloop()

    def Welcome_Page(self):
        self.clear()
        self.title("Welcome Page")
        self.geometry("530x300")
        self.resizable(False, False)
        Label(self, text="Welcome To Fox Files Bank", font="Arial 14 bold", bg="black", fg="white").place(x=100, y=80, height=20, width=350)
        Button(self, command=self.Login_Teller, text="Teller Login", font="Arial 14 bold", bg="blue", fg="white").place(x=330, y=170, height=50, width=130)
        Label(self, text="Or", font="Arial 14 bold", bg="black", fg="white").place(x=250, y=180, height=20, width=50)
        Button(self, command=self.LogIn_client, text="Client Login", font="Arial 14 bold", bg="blue", fg="white").place(x=80, y=170, height=50, width=130)

    def LogIn_client(self):
        self.clear()
        self.title("Client Login Page")
        self.geometry("470x300")
        Label(self, text="Account Number: ", font="Arial 10 bold", bg="black", fg="white").place(x=-15, y=85, height=20, width=220)
        self.AccEnt = Entry(self, width=10, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.AccEnt.place(x=150, y=85, height=20, width=220)
        Label(self, text="PASSWORD: ", font="Arial 9 bold", bg="black", fg="white").place(x=0, y=120, height=20, width=220)
        self.PassEnt = Entry(self, width=10, bd=1, font="Arial 17 bold", bg="lightGrey", show="*")
        self.PassEnt.place(x=150, y=120, height=20, width=220)
        Button(self, command=self.Check, text="Log In", font="Arial 12 bold", bg="blue", fg="white").place(x=210, y=150, height=22, width=100)
        Label(self, text="Or", font="Arial 11 bold", bg="black", fg="white").place(x=190, y=200, height=20, width=50)
        Button(self, text="Sign Up", font="Arial 10", bg="black", fg="white", command=self.SignUp).place(x=230, y=200, height=20, width=55)
        Button(self, text="Back", font="Arial 10", bg="black", fg="white", command=self.Welcome_Page).grid(row=0, column=1)

    def Login_Teller(self):
        self.clear()
        self.title("Teller Login")
        self.geometry("470x200")
        Label(self, text="Teller ID: ", font="Arial 9 bold", bg="black", fg="white").place(x=15, y=50, height=20, width=220)
        self.TellerIDEnt = Entry(self, width=10, font="Arial 12 bold", bg="lightGrey")
        self.TellerIDEnt.place(x=150, y=50, height=20, width=220)
        Label(self, text="PASSWORD: ", font="Arial 9 bold", bg="black", fg="white").place(x=0, y=85, height=20, width=220)
        self.TellerPassEnt = Entry(self, width=10, bd=1, font="Arial 17 bold", bg="lightGrey", show="*")
        self.TellerPassEnt.place(x=150, y=85, height=20, width=220)
        Button(self, command=self.Check_Teller, text="Log In", font="Arial 12 bold", bg="blue", fg="white").place(x=210, y=130, height=22, width=100)
        Button(self, text="Back", font="Arial 10", bg="black", fg="white", command=self.Welcome_Page).grid(row=0,column=1)

    def Check(self):
        for acc in self.bank.Accounts:
            if str(self.AccEnt.get()) == str(acc.AccountNum) and self.PassEnt.get() == acc.PassWord:
                self.current_account = acc
                self.client_menu()
                return messagebox.showinfo('Login Successfully', f'Welcome {acc.Name}')
        messagebox.showerror('Login Failed', 'One of your entries is incorrect...!')

    def Check_Teller(self):
        teller_id = self.TellerIDEnt.get()
        password = self.TellerPassEnt.get()
        for teller in self.bank.Tellers:
            if teller.TellerID == teller_id and teller.Password == password:
                self.teller_menu()
                return messagebox.showinfo('Login Successfully', f'Welcome {teller.name}')
            else:
                messagebox.showerror('Login Failed', 'Invalid Teller ID or Password.')

    def SignUp(self):
        self.clear()
        self.title("Sign Up Page")
        self.geometry("470x400")
        Label(self, text="ID: ", font="Arial 10 bold", bg="black", fg="white").place(x=30, y=50, height=20, width=220)
        self.idEnt = Entry(self, width=10, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.idEnt.place(x=150, y=50, height=20, width=220)
        Label(self, text="Account Number: ", font="Arial 10 bold", bg="black", fg="white").place(x=-15, y=85, height=20, width=220)
        self.AccEnt = Entry(self, width=10, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.AccEnt.place(x=150, y=85, height=20, width=220)
        Label(self, text="PASSWORD: ", font="Arial 9 bold", bg="black", fg="white").place(x=0, y=120, height=20, width=220)
        self.PassEnt = Entry(self, width=10, bd=1, font="Arial 17 bold", bg="lightGrey", show="*")
        self.PassEnt.place(x=150, y=120, height=20, width=220)
        Label(self, text="NAME: ", font="Arial 9 bold", bg="black", fg="white").place(x=20, y=155, height=20, width=220)
        self.nameEnt = Entry(self, width=10, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.nameEnt.place(x=150, y=155, height=20, width=220)
        Label(self, text="ADDRESS: ", font="Arial 9 bold", bg="black", fg="white").place(x=10, y=190, height=20, width=220)
        self.addressEnt = Entry(self, width=10, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.addressEnt.place(x=150, y=190, height=20, width=220)
        Label(self, text="PHONE NUMBER: ", font="Arial 9 bold", bg="black", fg="white").place(x=-10, y=225, height=20, width=220)
        self.phoneEnt = Entry(self, width=10, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.phoneEnt.place(x=150, y=225, height=20, width=220)
        Label(self, text="Cash: ", font="Arial 9 bold", bg="black", fg="white").place(x=20, y=260, height=20, width=220)
        self.balanceEnt = Entry(self, width=10, bd=1, font="Arial 15 bold", bg="lightGrey")
        self.balanceEnt.place(x=150, y=260, height=20, width=220)
        Button(self, command=self.handle_signup, text="Sign Up", font="Arial 12 bold", bg="blue", fg="white").place(x=210, y=300, height=22, width=100)

    def handle_signup(self):
        account_number = self.AccEnt.get()
        ID = self.idEnt.get()
        name = self.nameEnt.get()
        location = self.addressEnt.get()
        password = self.PassEnt.get()
        phone = self.phoneEnt.get()
        bala = self.balanceEnt.get()

        if account_number and ID and name and location and password and phone and bala:
            self.bank.CreateAcc(int(account_number), ID, name, location, phone, password, float(bala))
            self.LogIn_client()
        else:
            messagebox.showerror("Input Error", "Please fill all fields.")

    def client_menu(self):
        self.clear()
        self.title("Client Permissions")
        self.geometry("550x400")
        Button(self, command=self.withdraw, text="Withdraw", font="Arial 14 bold", bg="blue", fg="white").place(x=330, y=50, height=50, width=140)
        Button(self, command=self.deposit, text="Deposit", font="Arial 14 bold", bg="blue", fg="white").place(x=80, y=50, height=50, width=140)
        Button(self, command=self.display_data, text="Display Data", font="Arial 14 bold", bg="blue", fg="white").place(x=80, y=170, height=50, width=140)
        Button(self, command=self.show_transactions, text="Transactions", font="Arial 14 bold", bg="blue", fg="white").place(x=330, y=170, height=50, width=140)
        Button(self, text="Log Out", font="Arial 14 bold", bg="red", fg="white", command=self.Welcome_Page).place(x=210, y=280, height=50, width=140)

    def teller_menu(self):
        self.clear()
        self.title("Teller Menu")
        self.geometry("550x400")
        Button(self, command=self.add_loan, text="Add Loan to Client", font="Arial 14 bold", bg="blue", fg="white").place(x=150, y=50, height=50, width=250)
        Button(self, command=self.search_client, text="Search Client", font="Arial 14 bold", bg="blue", fg="white").place(x=150, y=120, height=50, width=250)
        Button(self, command=self.display_all_clients, text="Display All Clients", font="Arial 14 bold", bg="blue", fg="white").place(x=150, y=190, height=50, width=250)
        Button(self, text="Log Out", font="Arial 14 bold", bg="red", fg="white", command=self.Welcome_Page).place(x=210, y=300, height=50, width=140)

    def add_loan(self):
        self.clear()
        self.title("Add Loan")
        self.geometry("500x250")
        Label(self, text="Account Number:", font="Arial 10 bold", bg="black", fg="white").pack(pady=10)
        self.loan_account_entry = Entry(self, width=20, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.loan_account_entry.pack(pady=10)
        Label(self, text="Loan Amount:", font="Arial 10 bold", bg="black", fg="white").pack(pady=10)
        self.loan_amount_entry = Entry(self, width=20, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.loan_amount_entry.pack(pady=10)
        Button(self, text="Add Loan", command=self.perform_add_loan, font="Arial 12 bold", bg="blue", fg="white").pack(pady=10)
        Button(self, text="Back", font="Arial 8", bg="black", fg="white", command=self.teller_menu).pack(side="left")

    def perform_add_loan(self):
        account_num = int(self.loan_account_entry.get())
        loan_amount = float(self.loan_amount_entry.get())
        self.bank.Add_Loan(account_num, loan_amount)
        self.teller_menu()

    def search_client(self):
        self.clear()
        self.title("Search Client")
        self.geometry("500x170")
        Label(self, text="Enter Account Number or Phone Number or ID:", font="Arial 10 bold", bg="black", fg="white").pack(pady=10)
        self.search_entry = Entry(self, width=20, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.search_entry.pack(pady=10)
        Button(self, text="Search", command=self.perform_search_client, font="Arial 12 bold", bg="blue", fg="white").pack(pady=10)
        Button(self, text="Back", font="Arial 8", bg="black", fg="white", command=self.teller_menu).pack(side="left")

    def perform_search_client(self):
        search_value = self.search_entry.get()
        client = self.bank.Search_Client(search_value)
        if client:
            messagebox.showinfo("Client Found", "\n".join(client.Display_Data()))
        else:
            messagebox.showerror("Error", "Client not found.")
        self.teller_menu()

    def display_all_clients(self):
        clients_data = [client.Display_Data()[0] for client in self.bank.Accounts]
        if clients_data:
            messagebox.showinfo("All Clients Data", "\n\n".join(clients_data))
        else:
            messagebox.showinfo("All Clients Data", "No clients found.")
        self.teller_menu()

    def withdraw(self):
        self.clear()
        self.title("Withdraw")
        self.geometry("400x180")
        Label(self, text="Enter amount to withdraw:", font="Arial 10 bold", bg="black", fg="white").pack(pady=10)
        self.amount_entry = Entry(self, width=20, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.amount_entry.pack(pady=10)
        Button(self, text="Withdraw", command=self.perform_withdraw, font="Arial 12 bold", bg="blue", fg="white").pack(pady=10)
        Button(self, text="Back", font="Arial 9", bg="black", fg="white", command=self.client_menu).pack(side="left")


    def perform_withdraw(self):
        amount = float(self.amount_entry.get())
        if self.current_account.WithDraw(amount):
            messagebox.showinfo("Success", f"Withdrew {amount} successfully!")
            self.client_menu()
        else:
            messagebox.showerror("Error", "Insufficient funds or invalid amount.")
            self.client_menu()

    def deposit(self):
        self.clear()
        self.title("Deposit")
        self.geometry("500x180")
        Label(self, text="Enter amount to deposit:", font="Arial 10 bold", bg="black", fg="white").pack(pady=10)
        self.amount_entry = Entry(self, width=20, bd=1, font="Arial 12 bold", bg="lightGrey")
        self.amount_entry.pack(pady=10)
        Button(self, text="Deposit", command=self.perform_deposit, font="Arial 12 bold", bg="blue", fg="white").pack(pady=10)
        Button(self, text="Back", font="Arial 8", bg="black", fg="white", command=self.client_menu).pack(side="left")

    def perform_deposit(self):
        amount = float(self.amount_entry.get())
        if self.current_account.Deposit(amount):
            messagebox.showinfo("Success", f"Deposited {amount} successfully!")
            self.client_menu()
        else:
            messagebox.showerror("Error", "Invalid amount. Please enter a positive number.")
            self.client_menu()

    def display_data(self):
        data = self.current_account.Display_Data()
        messagebox.showinfo("Account Data", "\n#--------------------------\n".join(data))
        self.client_menu()

    def show_transactions(self):
        transactions = self.current_account.Show_Transactions()
        if transactions:
            messagebox.showinfo("Transactions", transactions)
        else:
            messagebox.showinfo("Transactions", "No transactions found.")
        self.client_menu()


    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()


BankGUI()
