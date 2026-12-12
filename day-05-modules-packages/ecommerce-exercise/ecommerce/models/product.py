class Product:
    def __init__(self, product_id, name, unit_price):
        self.product_id = product_id
        self.name = name
        self.unit_price = float(unit_price)

    def __repr__(self):
        return f"Product({self.product_id!r}, {self.name!r}, {self.unit_price})"
