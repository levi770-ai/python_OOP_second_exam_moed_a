from abc import ABC, abstractmethod

from second_test_python_OOP.customer import Customer
from second_test_python_OOP.paymentType import PaymentType


class Order(ABC):

    @abstractmethod
    def __init__(self, order_id: int, name, delivery_address, list_items,
                 order_customer, order_date, payment_type = PaymentType):

        self.__validate_order(order_customer, list_items)

        self.order_id = order_id
        self.name = name
        self.delivery_address = delivery_address
        self.list_items = list_items.copy()
        self.order_customer = order_customer
        self.order_date = order_date
        self.payment_type = payment_type
        self.order_total_price = self.calculate_total_price()

        self.order_customer.add_favorite_item(*self.list_items)

    def __validate_order (self, order_customer, list_items):
        if not isinstance(order_customer, Customer):
            raise Exception("order_customer must be customer")

        if not list_items:
            raise Exception ("list_items cannot be empty")


    @abstractmethod
    def calculate_total_price(self):
        return sum(item.item_price for item in self.list_items)

    @abstractmethod
    def __str__(self):
        pass