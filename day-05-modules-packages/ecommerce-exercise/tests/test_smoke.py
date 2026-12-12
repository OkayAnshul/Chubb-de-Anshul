from pathlib import Path

from ecommerce.models import Product, Item, Order, Invoice
from ecommerce.readers import JsonReader

records = JsonReader.read(Path("data/ecommerce.json"))

assert len(records) == 3
assert isinstance(records[0], Product)
assert isinstance(records[1], Order)
assert isinstance(records[2], Invoice)
assert all(isinstance(item, Item) for item in records[2].items)
assert len(records[2].items) == 2
assert records[2].subtotal == 1678.0
assert abs(records[2].tax_amount - 302.04) < 0.001
assert abs(records[2].total - 1980.04) < 0.001

print("All smoke tests passed")
