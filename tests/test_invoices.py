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


if __name__ == "__main__":
    unittest.main()
