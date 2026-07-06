from second_test_python_OOP.customerType import CustomerType
from second_test_python_OOP.gift import Gift


class Customer:

    def __init__(self, customer_id: int, first_name, last_name, email, delivery_address, customer_type = CustomerType.REGULAR,
                 customer_discount = None, favorite_items = None, gift = None):

        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.delivery_address = delivery_address
        self.customer_type = customer_type
        self.customer_discount = customer_discount
        self.favorite_items = favorite_items.copy() if favorite_items else []
        self.gift = gift

    def add_favorite_item(self, *items):
        for order_item in items:
            exists = False
            for the_item in self.favorite_items:
                if the_item.item_name == order_item.item_name:
                    print(f"the item: '{order_item.item_name}' already exists in the 'Favorite Items' list.")
                    exists = True
                    break
            if not exists:
                self.favorite_items.append(order_item)
                print(f"the item: '{order_item.item_name}' has been added to the 'Favorite Items' list.")


    def remove_favorite_item(self, item_name):
        for item in self.favorite_items:
            if item.item_name == item_name:
                self.favorite_items.remove(item)
                print(f"the item: '{item_name}' has been removed from the list of favorites.")
                return
        print(f"the item: '{item_name}' is not in the 'Favorite Items' list.")


    def take_gift(self, gift: Gift):
        if isinstance(gift, Gift):
            self.gift = gift
        else:
            raise Exception (f"The object '{gift}' is not a valid Gift!")

    def open_gift(self):
        if self.gift is not None:
            self.gift.open_gift()
            self.gift = None
        else:
            print("customer is no gift to open")

    def __str__(self):
        fav_names = ", ".join([item.item_name for item in self.favorite_items]) if self.favorite_items else "None"
        result = (f"=== Customer details - ID {self.customer_id} ===\n"
                  f"Name: {self.first_name} {self.last_name}\n"
                  f"Email: {self.email}\n"
                  f"Delivery address: {self.delivery_address}\n"
                  f"Favorite items: [{fav_names}]")
        if self.customer_discount:
            result += f"\ncustomer discount: {self.customer_discount}%"
        if self.gift:
            result += f"\nreceived a gift: yes."
        return result