# Pharmacy Management System - Technical Documentation

## Overview
This project is a Command-Line Interface (CLI) application built with Python to manage pharmacy operations. It allows users to handle drug sales, drug purchases, track inventory for reordering, and generate end-of-day sales reports. The system uses **SQLite** for data persistence and **SQLModel** (a wrapper around SQLAlchemy and Pydantic) for Object-Relational Mapping (ORM) and direct database interactions.

## Architecture & Database Design
The database (`database.db`) is structured using several SQLModel classes defined in `models.py`.

### Database Schema (Models)
1. **`Drugs`**
   - Represents the core inventory of drugs.
   - Fields: `drug_id` (PK), `drug_name`, `sell_price`, `storage_amount`, `min_stock`
2. **`Invoices` (Base Model)**
   - Base model representing general financial transactions.
   - Fields: `invoice_id` (PK), `total`, `created_at` (Defaults to current UTC time)
3. **`Sell_invoices` & `Purchase_invoices`**
   - Tables inheriting from `Invoices`. They store the master records for sales and purchases respectively.
4. **`Inv_details` (Base Model)**
   - Base model for invoice line items.
   - Fields: `detail_id` (PK), `drug_id` (FK to `drugs.drug_id`), `amount`, `sub_total`
5. **`Sell_inv_details` & `Purchase_inv_details`**
   - Tables inheriting from `Inv_details`.
   - `Sell_inv_details` adds `invoice_id` (FK to `sell_invoices.invoice_id`) and `unit_price`.
   - `Purchase_inv_details` adds `invoice_id` (FK to `purchase_invoices.invoice_id`) and `purchase_price`.

## Core Modules & Services

### 1. `main.py`
The entry point of the CLI application. It fetches the user's instruction and runs workflows by delegating to the corresponding functionality inside `services.py`.

### 2. `models.py`
Contains the database URL configuration (`sqlite:///database.db`) and declarative SQLModel class definitions. It also handles the initial creation of database tables if the file is executed directly. An auxiliary `Drug` standard Python class is also provided to locally pass around parsed input data before writing to the database.

### 3. `db.py`
Handles all low-level database operations using `Session` instances from SQLModel.
- `create_invoice(type_of_deal)`: Initializes a new empty `Sell_invoices` or `Purchase_invoices` depending on input type.
- `calc_inv_total(inv_id, type_of_deal)`: Iterates over and sums up the `sub_total` line-item values, and updates the invoice master record.
- `apply_inv_changes(inv_id, drugs, type_of_deal)`: Validates given amounts and appends line items into the database. Importantly, this function also applies inventory deduction (for sales) or inventory addition (for purchases).
- `get_reorder_names()`: Queries the DB for drugs where `storage_amount <= min_stock`.
- `get_sell_invoices_today()`: Queries the DB for all `Sell_invoices` created on the current local day.
- `available_drugs()`: Retrieves a list of all functional drugs and their prices for display purposes.

### 4. `services.py`
Contains the high-level business logic and UI (text-based logic).
- `get_instruction()`: Displays the UI menu and captures the selected menu action.
- `get_drugs_input(type)`: Wraps standard input to allow users to specify drug IDs, quantities, and (if purchasing) prices. Prevents logic crossover between Sell (needs amount) and Purchase (needs amount, price).
- **Core Operations**: `sell_drug_list()`, `purchase_drugs()`, `preview_reorder_list()`, `get_today_invoices()`. Implements `tabulate` for pretty printing.
