"""
Provides robust terminal UI interaction logic and acts as the orchestrator for 
sales, purchasing, and reporting actions.
"""
from models import Drug, Drugs
from db import (
    create_invoice,
    calc_inv_total,
    get_reorder_names,
    get_sell_invoices_today,
    apply_inv_changes,
    available_drugs,
    preview_invoice_total,
    delete_invoice,
)
from tabulate import tabulate

SELL = 0
PURCHASE = 1


def get_instruction():
    """
    Displays the home menu and prompts the user for the top-level command.
    
    Returns:
        int: Action number selected by the user.
    """
    welcome_message = """======================================
===== Pharmacy Management System =====
======================================"""
    print(welcome_message)
    instruction = int(
        input(
            """What you want to do?(choose the number of instruction)
1. sell
2. buy
3. Reorder List
4. End of Day report
5. Exit\n"""
        )
    )
    return instruction


def get_drugs_input(type_of_deal: int) -> list[Drug]:
    """
    Displays current drugs via tabulated terminal output and captures the user's
    sell or purchase inputs for a batch of drugs.
    
    Args:
        type_of_deal (int): Type of logic to run prompt (0 = Sell, 1 = Purchase)
    Returns:
        list[Drug]: In-memory list setup with the user's data values.
    """
    # showing available drugs in pretty manner
    ava_drugs = available_drugs()
    headers = ["id", "name", "price"]
    print(tabulate(ava_drugs, headers=headers, tablefmt="pretty"))
    
    # check sell or purchase to adjust input logic messages
    if type_of_deal == SELL:
        deal_type_str = "sell"
    else:
        deal_type_str = "purchase"
        
    # store input drugs and return it to handle
    while True:
        try:
            n = int(input(f"How many drugs you want to {deal_type_str}? "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            
    valid_drug_ids = [drug[0] for drug in ava_drugs]
    
    drugs = []
    for i in range(n):
        while True:
            try:
                print(f"Enter data of drug no. {i+1}:")
                drug_id = int(input("id: "))
                
                if drug_id not in valid_drug_ids:
                    print("Drug not found in local database.")
                    break
                
                amount = int(input("amount: "))
                
                if type_of_deal == PURCHASE:
                    price = float(input("purchase price: "))
                    drugs.append(Drug(drug_id, amount, price))
                else:
                    drugs.append(Drug(drug_id, amount))
                break
            except ValueError:
                print("Invalid input. id and amount must be integers (and price must be a number). Please try again.")
    return drugs


def sell_drug_list():
    """
    Executes the Sales workflow:
    - Scrapes user inputs
    - Instantiates a sell invoice
    - Attempts to process deductions down the inventory line.
    """
    # geting input for drugs the user want to sell
    drugs_data = get_drugs_input(SELL)
    # creating new invoice for the sell process
    invoice_id = create_invoice(SELL)
    if invoice_id:
        if not drugs_data:
            delete_invoice(invoice_id, SELL)
            print("empty invoice not saved")
            return
            
        print("\nDrugs to be sold:")
        valid_drug_map = {drug[0]: drug[1] for drug in available_drugs()}
        table_data = [[valid_drug_map.get(d.id, "Unknown"), d.amount] for d in drugs_data]
        print(tabulate(table_data, headers=["name", "amount"], tablefmt="pretty"))

        total = preview_invoice_total(drugs_data, SELL)
        print(f"Invoice Total: {total}")
        
        confirm = input("Do you want to confirm and save this invoice? (y/n): ")
        if confirm.lower() == 'y':
            # adding sell records to database and deducting numbers
            apply_inv_changes(invoice_id, drugs_data, SELL)
            final_total = calc_inv_total(invoice_id, SELL)
            print("Invoice saved successfully.")
        else:
            delete_invoice(invoice_id, SELL)
            print("Transaction cancelled. Invoice deleted.")


def purchase_drugs():
    """
    Executes the Purchase workflow:
    - Scrapes user inputs
    - Instantiates a purchase invoice
    - Validates restocking records and updates inventory numbers up.
    """
    # geting input for drugs the user want to purchase
    drugs_data = get_drugs_input(PURCHASE)
    # creating new invoice for the purchase process
    invoice_id = create_invoice(PURCHASE)
    if invoice_id:
        if not drugs_data:
            delete_invoice(invoice_id, PURCHASE)
            print("empty invoice not saved")
            return
            
        print("\nDrugs to be purchased:")
        valid_drug_map = {drug[0]: drug[1] for drug in available_drugs()}
        table_data = [[valid_drug_map.get(d.id, "Unknown"), d.amount, d.price] for d in drugs_data]
        print(tabulate(table_data, headers=["name", "amount", "price"], tablefmt="pretty"))

        total = preview_invoice_total(drugs_data, PURCHASE)
        print(f"Invoice Total: {total}")
        
        confirm = input("Do you want to confirm and save this invoice? (y/n): ")
        if confirm.lower() == 'y':
            apply_inv_changes(invoice_id, drugs_data, PURCHASE)
            calc_inv_total(invoice_id, PURCHASE)
            print("Invoice saved successfully.")
        else:
            delete_invoice(invoice_id, PURCHASE)
            print("Transaction cancelled. Invoice deleted.")


def preview_reorder_list():
    """
    Queries and displays formatted data of the items that have 
    storage quantities dropping below the designated minimum safety stock limits.
    """
    drugs:list[str] = get_reorder_names()
    table=tabulate(drugs, headers=[ "id","name"], tablefmt="pretty")
    print(table)



def get_today_invoices():
    """
    Outputs a summarized end-of-day sales report printing out invoice 
    totals generated within the current local day window.
    """
    print("Invoices Today: ")
    invoices = get_sell_invoices_today()
    end_result = 0
    for invoice in invoices:
        print(invoice[1])
        if invoice[1]:
            end_result += invoice[1]
        else:
            print(f"The invoice {invoice[0]} has no total")
    print(f"\nTotal Sales Today is: {end_result}")
