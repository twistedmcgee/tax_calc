from pydantic import BaseModel, Field

class DefaultsSchema(BaseModel):
    annual_expenses: float | None = Field(description="Assumed annual deductable expenses")
    tax_buffer: float = Field(description="%% buffer to add to tax withheld")
    super_rate: float = Field(description="%% of taxable income to assign to superannuation")