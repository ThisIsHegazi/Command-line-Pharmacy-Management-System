# 🏥 Python Command-line Pharmacy Management System

A simple, robust, and interactive Command-Line Interface (CLI) application for managing a modern pharmacy's day-to-day operations. This system handles sales, restock purchases, inventory alerts, and daily sales reporting, all backed by a lightweight SQLite database and modern Python tooling (**SQLModel**).

## ✨ Features
1. **Sell Drugs**: Interactive sales module that automatically recalculates inventory, checks stock availability, and creates detailed sales invoices.
2. **Purchase Drugs**: Restock module to process incoming shipments, record new inventory numbers, and track purchase invoices.
3. **Reorder List (Low Stock Alert)**: Automatically scans the database and alerts which drugs have fallen below their minimum required stock levels.
4. **End Of Day Report**: Calculates total sales made during the current day to help finalize daily accounting.

## 🛠️ Technologies Used
- **Python 3.13+**
- **SQLModel** (for Object-Relational Mapping / Database Modeling)
- **SQLite3** (Lightweight built-in server-less datastore)
- **Tabulate** (for printing pretty terminal tables)
- **uv** (for fast Python package management)

## 🚀 Setup & Installation

1. **Ensure you have Python 3.13+ installed.**
2. **Install dependencies** (the project uses `uv` but you can also use `pip`):
   ```bash
   # If using pip:
   pip install sqlmodel tabulate
   
   # Or using uv, leveraging the pyproject.toml / uv.lock:
   uv sync
   ```
3. **Initialize the Database**:
   The system relies on a `database.db` file. To guarantee your tables are instantiated, you can run the models script:
   ```bash
   python models.py
   ```

## 💻 Usage
Run the application by executing the main script:
```bash
python main.py
```
You will be greeted by a terminal menu:
```text
======================================
===== Pharmacy Management System =====
======================================
What you want to do?(choose the number of instruction)
1. sell
2. buy
3. Reorder List
4. End of Day report
5. Exit
```

### 📋 Example Drug Inventory IDs:
For quick testing, a few predefined drugs may include:
- `1` : paramol
- `2` : paracetamol
- `3` : panadol
- `4` : adol
- `5` : cold free

## 📖 Technical Documentation
For detailed information regarding database schema, core modules, and data flow, please refer to [DOCUMENTATION.md](DOCUMENTATION.md).