# STUDENT-EXPENSES-TRACKER
A Python-based expense tracker using JSON for data storage and management.

# Student Expense Tracker 💰

A simple command-line based expense tracker built using Python. This project helps users manage their daily expenses, organize spending by category, and calculate total expenses. It uses JSON for storing data locally.

## 🚀 Features

- **Add Expenses:** Record an expense with amount, category, and description.
- **View Expenses:** Display all recorded expenses along with their date and time.
- **Calculate Totals:** Calculate total spending and category-wise expenses.
- **Delete Expenses:** Remove an existing expense.
- **Update Expenses:** Modify the amount, category, or description of an expense.
- **Input Validation:** Handle invalid inputs and prevent incorrect entries.
- **JSON Storage:** Save and load expense records using a JSON file.
- **Error Handling:** Handle missing or empty JSON files without crashing.

## 🛠️ Technologies Used

- Python 3
- JSON
- Datetime module

## 📂 Project Structure

```text
Student-Expense-Tracker/
│
├── Expense_Tracker.py
├── Expenses.json
├── README.md
└── .gitignore
```

## ▶️ How to Run

1. Clone this repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd Student-Expense-Tracker
   ```

3. Run the Python file:

   ```bash
   python Expense_Tracker.py
   ```

## 💾 Data Storage

Expense records are stored locally in `Expenses.json`.

Each record contains:
- Amount
- Category
- Description
- Date and time

The program can also handle an empty or missing JSON file.

## 🎯 Learning Outcomes

Through this project, I practised:

- Python functions and modular programming
- Lists and dictionaries
- Loops and conditional statements
- Exception handling
- Input validation
- File handling and JSON operations
- CRUD operations (Create, Read, Update, Delete)

## 👨‍💻 Author

Created as a Python learning project to strengthen programming fundamentals and practical problem-solving skills.
