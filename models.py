from datetime import datetime, timezone
from sqlmodel import Field, SQLModel, create_engine


class Drugs(SQLModel, table=True):
    drug_id: int | None = Field(default=None, primary_key=True)
    drug_name: str
    sell_price: float
    storage_amount: int
    min_stock: int


class Invoices(SQLModel):
    invoice_id: int | None = Field(default=None, primary_key=True)
    total: float | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class Sell_invoices(Invoices, table=True):
    pass


class Purchase_invoices(Invoices, table=True):
    pass


class Inv_details(SQLModel):
    detail_id: int | None = Field(default=None, primary_key=True)
    drug_id: int = Field(foreign_key="drugs.drug_id")
    amount: int
    sub_total: float


class Sell_inv_details(Inv_details, table=True):
    invoice_id: int = Field(foreign_key="sell_invoices.invoice_id")
    unit_price: float = Field(foreign_key="drugs.sell_price")


class Purchase_inv_details(Inv_details, table=True):
    invoice_id: int = Field(foreign_key="purchase_invoices.invoice_id")
    purchase_price: float = 0


class Drug:
    def __init__(self, id, amount, price: float = 0) -> None:
        self.id: int = id
        self.amount: int = amount
        self.price = price


DB_URL = "sqlite:///database.db"
engine = create_engine(DB_URL)


def create_all_tables_db():
    SQLModel.metadata.create_all(engine)


if __name__ == "__main__":
    create_all_tables_db()
