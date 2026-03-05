from models import (
    Drug,
    Drugs,
    Purchase_inv_details,
    Purchase_invoices,
    Sell_inv_details,
    Sell_invoices,
    engine,
)
from sqlmodel import Session, select
from datetime import datetime, date, time, timedelta


def create_invoice(type_of_deal):
    with Session(engine) as session:
        if type_of_deal == 1:
            inv = Purchase_invoices()
        else:
            inv = Sell_invoices()
        session.add(inv)
        session.commit()
        session.refresh(inv)
        return inv.invoice_id


def calc_inv_total(inv_id: int, type_of_deal: int):
    with Session(engine) as session:
        if type_of_deal == 0:
            invoice = session.get(Sell_invoices, inv_id)
            table = Sell_inv_details
        else:
            invoice = session.get(Purchase_invoices, inv_id)
            table = Purchase_inv_details
        if invoice:
            statement = select(table).where(table.invoice_id == invoice.invoice_id)
            all_sub_total = session.exec(statement).all()
            invoice.total = sum([i.sub_total for i in all_sub_total])
            session.add(invoice)
            session.commit()
            return invoice.total


def data_to_dict(drug: Drug, local_drug: Drugs, inv_id, type_of_deal):
    """
    Get data and convert it into dictionary to be returned
         and used using ( ** ) unpacking operator
    """
    inv_data = {
        "drug_id": drug.id,
        "invoice_id": inv_id,
    }
    # check for drug price if there is any change purchase price
    if drug.price == 0:
        drug.price = local_drug.sell_price

    # adjusting logic behavior if the deal is sell or purchase
    if type_of_deal == 1:
        inv_data["purchase_price"] = drug.price
    else:
        inv_data["unit_price"] = local_drug.sell_price

        # check if sell amount is available in storage and auto sell available amount if not
        if drug.amount > local_drug.storage_amount:
            if local_drug.storage_amount > 0:
                print(
                    f"Only {local_drug.storage_amount} available of drug {local_drug.drug_id}"
                )
                drug.amount = local_drug.storage_amount
            else:
                print(f"drug {local_drug.drug_id} is out of stock")
                drug.amount = 0

        inv_data["amount"] = drug.amount
        inv_data["sub_total"] = drug.amount * drug.price
    return inv_data


def apply_inv_changes(inv_id: int, drugs: list[Drug], type_of_deal: int):
    with Session(engine) as session:
        for drug in drugs:
            local_drug = session.get(Drugs, drug.id)
            if local_drug:
                dict_data = data_to_dict(drug, local_drug, inv_id, type_of_deal)
                if type_of_deal == 0:
                    inv_details = Sell_inv_details(**dict_data)
                    local_drug.storage_amount -= inv_details.amount
                else:
                    inv_details = Purchase_inv_details(**dict_data)
                    local_drug.storage_amount += inv_details.amount

            else:
                print("Drug was not found in our database")
                continue
            session.add(inv_details)
            session.add(local_drug)
            session.commit()


def get_reorder_names() -> list[str]:
    with Session(engine) as session:
        statement = select(Drugs.drug_id,Drugs.drug_name).where(
            Drugs.storage_amount <= Drugs.min_stock
        )
        names = session.exec(statement).all()
        return list(names)


def get_sell_invoices_today() -> list:
    with Session(engine) as session:
        today_start = datetime.combine(date.today(), time.min)
        tomorrow_start = today_start + timedelta(days=1)
        statement = select(Sell_invoices.invoice_id, Sell_invoices.total).where(
            Sell_invoices.created_at >= today_start,
            Sell_invoices.created_at < tomorrow_start,
        )
        invoices = session.exec(statement).all()
    return list(invoices)


def available_drugs():
    with Session(engine) as session:
        statement = select(Drugs.drug_id, Drugs.drug_name, Drugs.sell_price)
        drugs = session.exec(statement).all()
        return list(drugs)
