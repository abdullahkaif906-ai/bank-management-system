# bank-management-system
A simple menu-driven Bank Management System built in Python, supporting account creation, deposits, withdrawals, transfers, balance checks, and account deletion using in-memory data storage.
<BR/>
## 📌 Project Info

- **Course:** CS101 — Information and Communication Technology
- **Project Title:** Bank Management System using Python
- **Members:**
  1. Abdullah Kaif
  2. Faria Umeed Shah
  
## ✨ Features

- **Create New Account** — Add a customer with account number, name, account type, and initial balance
- **Deposit Money** — Add funds to an existing account
- **Withdraw Money** — Withdraw funds with insufficient-balance checks
- **Check Balance** — View a specific account's name, number, and balance
- **Transfer Money** — Move funds between two valid accounts
- **View All Accounts** — List every account currently stored
- **Delete Account** — Remove an account from the system
- **Exit** — Safely terminate the program

## 🖥️ Menu Preview

========== BANK MANAGEMENT SYSTEM ==========  <br/>

Create New Account <br/>
Deposit Money <br/>
Withdraw Money <br/>
Check Balance <br/>
Transfer Money <br/>
View All Accounts <br/>
Delete Account <br/>
Exit <br/>

## 🛠️ Tech Stack

- **Language:** Python 3
- **Data Storage:** In-memory Python dictionary (no external database)

## 🚀 How to Run

1. Clone this repository
```bash
   git clone https://github.com/your-username/bank-management-system.git
```
2. Navigate into the project folder
```bash
   cd bank-management-system
```
3. Run the program
```bash
   python BankManagement.py
```
4. Follow the on-screen menu to interact with the system

## 📂 Project Structure

bank-management-system/  <br/>
│
├── BankManagement.py # Main program file <br/>
└── README.md # Project documentation <br/>


## 📖 How It Works

All account data is stored in a Python dictionary called `accounts`, where each key is an account number and the value holds the customer's name, account type, and balance. The program runs in a loop, displaying a menu and calling the corresponding function based on user input, until the user chooses to exit.

## ⚠️ Notes / Limitations

- Data is stored **in memory only** — all accounts are lost once the program exits (no file or database persistence)
- No authentication or password protection is implemented
- Intended as an educational/academic project, not for production banking use
