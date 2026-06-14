# Bank Account OOP Project (Python 103)

A simple Bank Account management program built using Object-Oriented 
Programming (OOP) concepts in Python.

## 📋 Description
This project simulates a basic bank account system where a user can:
- Create an account
- Deposit money
- Withdraw money
- Check their current balance
- View the exact date and time of each transaction

## 🎯 OOP Concepts Used
- **Encapsulation**: The account balance (`__balance`) is private and can 
  only be accessed through controlled methods and a getter property.
- **Properties**: A `@property` decorator is used to safely expose the 
  balance without allowing direct modification.
- **Input Validation**: Deposit and withdrawal methods validate amounts 
  before modifying the balance.

## 🚀 How to Run
1. Make sure you have Python 3 installed.
2. Run the file:
```bash
python Bank_Account.py
```

## 📸 Example Output
```
Invalid amount. Please enter a value
Successfully deposited 50 on Thursday, 04 June 2026, 02:44pm. Your new balance is 50
---
Sorry, the balance is insufficient.
Successfully withdrawn 20 on Thursday, 04 June 2026, 02:44pm. Your new balance is 30
---
Your current balance is: 30 SAR.
```

## 🛠️ Built With
- Python 3
- `datetime` module

## 👤 Author
Abdulaziz
