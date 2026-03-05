from models import Drug, Drugs
from db import (
    create_invoice,
    calc_inv_total,
    get_reorder_names,
    get_sell_invoices_today,
    apply_inv_changes,
    available_drugs,
)
from tabulate import tabulate

SELL = 0
PURCHASE = 1


def get_instruction():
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
4. End of Day report\n"""
        )
    )
    return instruction


def get_drugs_input(type: int) -> list[Drug]:

    # showing available drugs in pretty manner
    ava_drugs = available_drugs()
    headers = ["id", "name", "price"]
    print(tabulate(ava_drugs, headers=headers, tablefmt="pretty"))
    # check sell or purchase to adjust input logic messages
    if type == SELL:
        type_of_deal = "sell"
        drug_data_needed = "\n(id, amount)"
    else:
        type_of_deal = "purchase"
        drug_data_needed = "(id, amount, purchase price)"
    # store input drugs and return it to handle
    n = int(input(f"How many drugs you want to {type_of_deal}? "))
    drugs = []
    for i in range(n):
        drug = (
            input(f"Enter data of drug no. {i+1}: {drug_data_needed}\n").strip().split()
        )
        drugs.append(Drug(*[int(i) for i in drug]))
    return drugs


def sell_drug_list():
    # geting input for drugs the user want to sell
    drugs_data = get_drugs_input(SELL)
    # creating new invoice for the sell process
    invoice_id = create_invoice(SELL)
    if invoice_id:
        # adding sell records to database
        apply_inv_changes(invoice_id, drugs_data, SELL)
        total = calc_inv_total(invoice_id, SELL)
        print(f"Invoice Total: {total}")


def purchase_drugs():
    # geting input for drugs the user want to purchase
    drugs_data = get_drugs_input(PURCHASE)
    # creating new invoice for the purchase process
    invoice_id = create_invoice(PURCHASE)
    if invoice_id:
        apply_inv_changes(invoice_id, drugs_data, PURCHASE)
        calc_inv_total(invoice_id, PURCHASE)


def preview_reorder_list():
    drugs:list[str] = get_reorder_names()
    table=tabulate(drugs, headers=[ "id","name"], tablefmt="pretty")
    print(table)



def get_today_invoices():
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
