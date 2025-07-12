from pydantic import BaseModel, Field
from app.core import settings

class CalcInputSchema(BaseModel):
    invoice_amount: float = Field(description="Weekly invoice amount")
    annual_expenses: float | None = Field(
        description="Assumed annual deductable expenses",
        default=settings.ANNUAL_EXPENSES
    )
    tax_buffer: float | None = Field(
        description="%% buffer to add to tax withheld",
        default=settings.TAX_BUFFER
    )
    super_rate: float | None = Field(
        description="%% of taxable income to assign to superannuation",
        default=settings.SUPER_RATE
    )

class CalcOutputSchema(BaseModel):
    invoice_amount: float = Field(description="Provided weekly invoice amount")
    annual_expenses: float | None = Field(description="Assumed annual deductable expenses")
    taxable_income: float = Field(description="Calculated taxable income for this weekly invoice amount")
    tax_to_withhold: float = Field(description="Calculated tax to be withheld for this weekly invoice amount")
    super_to_withhold: float = Field(description="Calculated superannuation to be withheld for this weekly invoice amount")
