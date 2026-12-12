class Order:
    def __init__(self, order_id, customer_name, product_ids, status):
        self.order_id = order_id
        self.customer_name = customer_name
        # copy, so changing the caller's list doesn't change the order
        self._product_ids = list(product_ids)
        self.status = status

    @property
    def product_ids(self):
        return list(self._product_ids)

    def __repr__(self):
        return (f"Order({self.order_id!r}, {self.customer_name!r}, "
                f"{self._product_ids}, {self.status!r})")
