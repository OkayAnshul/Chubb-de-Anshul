class Item:
    def __init__(self, product_id, description, quantity, unit_price):
        self.product_id = product_id
        self.description = description
        self.quantity = quantity
        self.unit_price = float(unit_price)

    @property
    def line_total(self):
        return self.quantity * self.unit_price

    def __repr__(self):
        return (f"Item({self.product_id!r}, {self.description!r}, "
                f"{self.quantity}, {self.unit_price})")
