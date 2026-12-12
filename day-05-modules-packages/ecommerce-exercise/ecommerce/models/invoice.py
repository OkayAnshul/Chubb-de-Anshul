class Invoice:
    def __init__(self, invoice_id, order_id, items, tax_rate):
        self.invoice_id = invoice_id
        self.order_id = order_id
        self.items = list(items)
        self.tax_rate = tax_rate

        for item in self.items:
            if item.quantity <= 0:
                raise ValueError(f"Quantity must be positive: {item}")

    def find_item(self, product_id):
        for item in self.items:
            if item.product_id == product_id:
                return item
        return None

    @property
    def subtotal(self):
        return sum(item.line_total for item in self.items)

    @property
    def tax_amount(self):
        return self.subtotal * self.tax_rate

    @property
    def total(self):
        return self.subtotal + self.tax_amount

    def __repr__(self):
        return (f"Invoice({self.invoice_id!r}, {self.order_id!r}, "
                f"{self.items}, {self.tax_rate})")
