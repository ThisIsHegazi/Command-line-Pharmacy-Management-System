"""
Main entry point for the Command-line Pharmacy Management System.
This script orchestrates the user interaction by continually requesting
instructions and delegating work to the appropriate functions in services.py.
"""
from services import (
    get_instruction,
    sell_drug_list,
    purchase_drugs,
    preview_reorder_list,
    get_today_invoices,
)


def main():
    """
    Main application loop.
    Fetches the user instruction and calls the corresponding service function.
    """
    while True:
        inst = get_instruction()
        if inst == 1:
            # User chose to sell drugs
            sell_drug_list()
        elif inst == 2:
            # User chose to purchase/restock drugs
            purchase_drugs()
        elif inst == 3:
            # User chose to view drugs running low on stock
            print("\nDrugs to Reorder: \n")
            preview_reorder_list()
        elif inst == 4:
            # User chose to see today's profit/sales report
            get_today_invoices()
        elif inst == 5:
            # User chose to exit
            break


if __name__ == "__main__":
    main()
