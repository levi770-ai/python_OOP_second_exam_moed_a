from overrides import overrides

from second_test_python_OOP.order import Order


class RegularOrder(Order):
    def __init__(self, order_id, name, delivery_address, list_items,
                 order_customer, order_date, payment_type):
        super().__init__(order_id, name, delivery_address, list_items,
                 order_customer, order_date, payment_type)

    @overrides
    def calculate_total_price(self):
        return super().calculate_total_price()

    @overrides
    def __str__(self):
        items_str = ", ".join([item.item_name for item in self.list_items])
        return (f"=== Order Details: ID {self.order_id} ===\n"
                f"Description: {self.name}\n"
                f"Customer: {self.order_customer.first_name} {self.order_customer.last_name}\n"
                f"Delivery Address: {self.delivery_address}\n"
                f"Items: [{items_str}]\n"
                f"Total Price: {self.order_total_price}$\n"
                f"Payment Method: {self.payment_type.value}")