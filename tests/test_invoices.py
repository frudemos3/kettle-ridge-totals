import unittest

from invoices import invoice_total


class InvoiceTotalTest(unittest.TestCase):
    def test_kr_1042_tent_and_stove(self):
        # Support ticket: the customer was charged 277.75, the right total is 277.76.
        lines = [
            {"sku": "TENT-RL2", "name": "Ridgeline 2 tent", "price": 189.95, "qty": 1},
            {"sku": "STOVE-TR", "name": "Trail stove", "price": 64.99, "qty": 1},
        ]
        self.assertEqual(invoice_total(lines), 277.76)

    def test_kr_1043_headlamp(self):
        lines = [{"sku": "LAMP-HD", "name": "Headlamp", "price": 29.95, "qty": 1}]
        self.assertEqual(invoice_total(lines), 32.63)

    def test_exact_half_cent_rounds_up(self):
        # 30.00 * 1.0895 = 32.685 exactly.
        lines = [{"sku": "MAT-FM", "name": "Foam mat", "price": 30.00, "qty": 1}]
        self.assertEqual(invoice_total(lines), 32.69)

    def test_zero_dollar_invoice(self):
        free = [{"sku": "STKR-KR", "name": "Sticker", "price": 0.00, "qty": 1}]
        self.assertEqual(invoice_total(free), 0.00)
        self.assertEqual(invoice_total([]), 0.00)


if __name__ == "__main__":
    unittest.main()
