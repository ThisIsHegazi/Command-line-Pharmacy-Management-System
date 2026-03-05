"""
Database models and schema definitions using SQLModel.
This module defines the SQLite database structure for drugs, invoices, 
and invoice line items (details).
"""
from datetime import datetime, timezone
from sqlmodel import Field, SQLModel, create_engine


class Drugs(SQLModel, table=True):
    """
    Represents the main inventory table for drugs.
    """
    drug_id: int | None = Field(default=None, primary_key=True)
    drug_name: str
    sell_price: float
    storage_amount: int
    min_stock: int  # Threshold for triggering a reorder alert


class Invoices(SQLModel):
    """
    Base model for financial transactions (invoices).
    """
    invoice_id: int | None = Field(default=None, primary_key=True)
    total: float | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class Sell_invoices(Invoices, table=True):
    """
    Table storing master records for customer sales.
    """
    pass


class Purchase_invoices(Invoices, table=True):
    """
    Table storing master records for restock purchases.
    """
    pass


class Inv_details(SQLModel):
    """
    Base model for individual line items inside an invoice.
    """
    detail_id: int | None = Field(default=None, primary_key=True)
    drug_id: int = Field(foreign_key="drugs.drug_id")
    amount: int
    sub_total: float


class Sell_inv_details(Inv_details, table=True):
    """
    Line items specifically tied to a Sell_invoice.
    Logs the selling price at the time of the transaction.
    """
    invoice_id: int = Field(foreign_key="sell_invoices.invoice_id")
    unit_price: float = Field(foreign_key="drugs.sell_price")


class Purchase_inv_details(Inv_details, table=True):
    """
    Line items specifically tied to a Purchase_invoice.
    Logs the purchasing cost at the time of the transaction.
    """
    invoice_id: int = Field(foreign_key="purchase_invoices.invoice_id")
    purchase_price: float = 0


class Drug:
    """
    A simple helper class used to momentarily hold structured 
    user input before inserting it into the database schema.
    """
    def __init__(self, id, amount, price: float = 0) -> None:
        self.id: int = id
        self.amount: int = amount
        self.price = price


# Database connection setup
DB_URL = "sqlite:///database.db"
engine = create_engine(DB_URL)


def create_all_tables_db():
    """
    Utility function to initialize the SQLite database 
    and create all tables defined by SQLModel metadata.
    """
    SQLModel.metadata.create_all(engine)


if __name__ == "__main__":
    # If run directly as a script, initialize the database tables
    create_all_tables_db()
