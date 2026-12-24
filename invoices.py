"""Invoice totals for Kettle Ridge.

Kettle Ridge is a made-up company that sells camping gear. All data here is made up.
"""

TAX_RATE = 0.0895  # made-up sales tax rate


def line_total(price, qty):
    return price * qty


def invoice_total(lines, tax_rate=TAX_RATE):
    """Total of an invoice in dollars, tax included, to the cent."""
    subtotal = sum(line_total(line["price"], line["qty"]) for line in lines)
    total = subtotal * (1 + tax_rate)
    return int(total * 100) / 100
