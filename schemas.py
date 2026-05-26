from pydantic import BaseModel


class ExpenseCreate(BaseModel):
    description: str
    amount: float
    category: str
    date: str


class ExpenseOut(BaseModel):
    id: int
    description: str
    amount: float
    category: str
    date: str
