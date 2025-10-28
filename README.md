#  Bank Management System (BMS)
### A Desktop Application Project using Python & Tkinter

This project is a simple yet functional desktop application designed to manage core banking operations. It is built using the **Python 3** programming language and the built-in **Tkinter** library for the Graphical User Interface (GUI).

The primary goal of this project is to simulate essential bank functionalities and serve as a practical demonstration of **Object-Oriented Programming (OOP)** principles in a GUI environment.

##  Key Features and Functionalities

The system offers two separate login environments: one for Clients and one for Bank Tellers (employees), each with specific permissions.

###  Client Permissions

Upon successful login with an Account Number and Password, clients can perform the following operations:

* **Deposit:** Add funds to the account balance.
* **Withdrawal:** Withdraw funds, with automatic checks for sufficient balance.
* **Display Data:** View all account details (Name, Address, Phone Number, Current Balance).
* **Transaction History:** View a complete log of all deposits and withdrawals.

###  Teller (Employee) Permissions

Tellers log in with a dedicated ID and Password to access administrative and management functions:

* **Add Loan:** Instantly add a specified loan amount to a client's account.
* **Search Client:** Find a client's details using their Account Number, ID, or Phone Number.
* **Display All Clients:** View the data for all registered accounts in the bank.

##  Technologies Used

| Technology | Description |
| :--- | :--- |
| **Python 3.x** | The main language used for the application logic. |
| **Tkinter** | Python's standard library for building the Graphical User Interface (GUI). |
| **OOP** | Used for code organization via structured classes (`Account`, `Teller`, `Bank`). |

##  How to Run the Application

### 1. Prerequisites

Ensure you have **Python 3.x** installed on your system. The `Tkinter` library is included by default with most standard Python distributions.

### 2. Execution

Run the main Python file directly from your terminal:

```bash
python [Your-Code-File-Name].py
