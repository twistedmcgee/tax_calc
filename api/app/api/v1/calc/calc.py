from enum import Enum
from app import schemas
from app.core import settings
from fastapi import APIRouter

def do_calc():
    def endpoint(
        item: schemas.CalcInputSchema
    ) -> schemas.CalcOutputSchema:
        taxable_income_annual = (item.invoice_amount * 52 - item.annual_expenses) / (1 + item.super_rate)
        taxable_income_week = taxable_income_annual / 52
        tax_to_withhold = taxable_income_annual * (settings.MEDICARE_LEVY + item.tax_buffer)
        for tax_table_line in settings.TAX_TABLE:
            if tax_table_line["start"] < taxable_income_annual:
                if tax_table_line["end"] < taxable_income_annual:
                    end_value = tax_table_line["end"]
                else:
                    end_value = taxable_income_annual
                tax_to_withhold += (end_value - tax_table_line["start"]) * tax_table_line["rate"]
        tax_to_withhold = tax_to_withhold / 52
        super_to_withhold = taxable_income_week * item.super_rate
        return {
            "invoice_amount": item.invoice_amount,
            "annual_expenses": item.annual_expenses,
            "taxable_income": taxable_income_week,
            "tax_to_withhold": tax_to_withhold,
            "super_to_withhold": super_to_withhold
        }
    return endpoint

def add_routes_to_router(router: APIRouter, tags: list[str | Enum] | None = None):
    router.add_api_route(
        "",
        do_calc(),
        methods=["POST"],
        tags=tags,
        description = "Perform calculation",
        operation_id = "calculate",
        summary = "Perform calcualtion",
    )
