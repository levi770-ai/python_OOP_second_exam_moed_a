
from overrides import overrides

from second_test_python_OOP.customerType import CustomerType
from second_test_python_OOP.order import Order


class VipOrder(Order):
    def __init__(self, order_id, name, delivery_address, list_items, order_customer, order_date, payment_type):

        self.is_valid = True
        try:
            super().__init__(order_id, name, delivery_address, list_items, order_customer, order_date, payment_type)
        except Exception as e:
            print(e)
            self.is_valid = False

            self.order_id = order_id
            self.name = name
            self.delivery_address = delivery_address
            self.list_items = []
            self.order_customer = order_customer
            self.order_total_price = 0
            self.order_date = order_date
            self.payment_type = payment_type

    @overrides
    def calculate_total_price(self):
        if not getattr(self, "is_valid", True) or self.order_customer.customer_type != CustomerType.VIP:
            if hasattr(self, "is_valid") and not  self.is_valid:
                return "the customer is not a VIP, the order failed, the order total is 0$"
            raise Exception("cannot calculate VIP price for a non-VIP customer.")
        total = super().calculate_total_price()
        discount = self.order_customer.customer_discount if self.order_customer.customer_discount else 0
        total -= (total * discount / 100)
        return total

    @overrides
    def __str__(self):
        if not self.is_valid:
            return f"=== Order Details: ID {self.order_id} (INVALID ORDER - Non-VIP Customer) ==="

        items_str = ", ".join([item.item_name for item in self.list_items])
        return (f"=== Order Details: ID {self.order_id} ===\n"
                f"Description: {self.name}\n"
                f"Customer: {self.order_customer.first_name} {self.order_customer.last_name}\n"
                f"Delivery Address: {self.delivery_address}\n"
                f"Items: [{items_str}]\n"
                f"Total Price: {self.order_total_price}$\n"
                f"Payment Method: {self.payment_type.value}")