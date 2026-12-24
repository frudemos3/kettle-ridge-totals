"""Invoice totals for Kettle Ridge.

Kettle Ridge is a made-up company that sells camping gear. All data here is made up.
"""

from decimal import ROUND_HALF_UP, Decimal

TAX_RATE = 0.0895  # made-up sales tax rate


def line_total(price, qty):
    return Decimal(str(price)) * qty


def invoice_total(lines, tax_rate=TAX_RATE):
    """Total of an invoice in dollars, tax included, to the cent."""
    subtotal = sum(line_total(line["price"], line["qty"]) for line in lines)
    total = subtotal * (1 + Decimal(str(tax_rate)))
    return float(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
