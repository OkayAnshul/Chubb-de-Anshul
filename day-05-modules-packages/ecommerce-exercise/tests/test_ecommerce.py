import unittest

from ecommerce.models import Invoice, Item
from ecommerce.readers import JsonReader


class TestEcommerce(unittest.TestCase):
    def test_empty_invoice(self):
        invoice = Invoice("INV0", "O0", [], 0.18)
        self.assertEqual(invoice.total, 0)

    def test_zero_quantity(self):
        item = Item("P1", "Pen", 0, 10)
        with self.assertRaises(ValueError):
            Invoice("INV0", "O0", [item], 0.18)

    def test_find_item(self):
        invoice = JsonReader.read_invoices("data/ecommerce.json")[0]
        self.assertEqual(invoice.find_item("SHIP").line_total, 80.0)
        self.assertIsNone(invoice.find_item("ABC"))

    def test_unknown_type(self):
        with self.assertRaises(ValueError):
            JsonReader.make_record({"record_type": "refund"})


if __name__ == "__main__":
    unittest.main()
