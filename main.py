from services import (
    get_instruction,
    sell_drug_list,
    purchase_drugs,
    preview_reorder_list,
    get_today_invoices,
)


def main():
    inst = get_instruction()
    if inst == 1:
        sell_drug_list()
    elif inst == 2:
        purchase_drugs()
    elif inst == 3:
        print("\nDrugs to Reorder: \n")
        preview_reorder_list()
    elif inst == 4:
        get_today_invoices()


if __name__ == "__main__":
    main()
