import sys

from ecommerce.models import Invoice
from ecommerce.readers import JsonReader


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m ecommerce <json-path>")
        return 1

    for record in JsonReader.read(sys.argv[1]):
        print(record)
        if isinstance(record, Invoice):
            print(f"Subtotal: {record.subtotal:.2f}")
            print(f"Tax:      {record.tax_amount:.2f}")
            print(f"Total:    {record.total:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
