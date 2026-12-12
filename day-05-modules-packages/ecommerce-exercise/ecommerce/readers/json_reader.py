import json
from pathlib import Path

from ecommerce.models import Product, Item, Order, Invoice


class JsonReader:
    @staticmethod
    def read(json_path):
        with Path(json_path).open(encoding="utf-8") as file:
            rows = json.load(file)

        records = []
        for row in rows:
            records.append(JsonReader.make_record(row))
        return records

    @staticmethod
    def read_invoices(json_path):
        invoices = []
        for record in JsonReader.read(json_path):
            if isinstance(record, Invoice):
                invoices.append(record)
        return invoices

    @staticmethod
    def make_record(row):
        record_type = row["record_type"]

        if record_type == "product":
            return Product(row["product_id"], row["name"], row["unit_price"])

        if record_type == "order":
            return Order(row["order_id"], row["customer_name"], row["product_ids"], row["status"])

        if record_type == "invoice":
            items = []
            for item in row["items"]:
                items.append(Item(item["product_id"], item["description"], item["quantity"], item["unit_price"]))
            return Invoice(row["invoice_id"], row["order_id"], items, row["tax_rate"])

        raise ValueError(f"Unsupported record_type: {record_type}")
