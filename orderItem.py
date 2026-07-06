


class OrderItem:
    def __init__(self, item_id: int, item_name, item_price):
        self.item_id = item_id
        self.item_name = item_name
        self.item_price = item_price

        if not item_name:
            raise  ValueError("item_name cannot be empty")

        if item_price <= 0:
            raise ValueError("price must be positive")