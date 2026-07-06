from datetime import datetime

from second_test_python_OOP.customer import Customer
from second_test_python_OOP.customerType import CustomerType
from second_test_python_OOP.electronicGift import ElectronicGift
from second_test_python_OOP.orderItem import OrderItem
from second_test_python_OOP.paymentType import PaymentType
from second_test_python_OOP.regularOrder import RegularOrder
from second_test_python_OOP.vipOrder import VipOrder


if __name__ == '__main__':

    item_pizza = OrderItem(1, "pizza", 55)
    item_cola = OrderItem(2, "cola", 10)
    item_milk = OrderItem(3, "milk", 8)

    the_gift = ElectronicGift()

    customer_1 = Customer(23, "Levi", "Roz", "levi@gmail.com", "aba chelkiha 5, jerusalem",
                          customer_type= CustomerType.REGULAR)
    customer_2 = Customer(18, "Sapirush", "Namir", "sapir@gmail.com", "katznekson 6, jerusalem",
                          customer_type= CustomerType.VIP, customer_discount=35)
    customer_3 = Customer(88, "Alex", "Titinsky", "alex@gmail.com", "rotshild 42, haifa",
                          customer_type=CustomerType.REGULAR, customer_discount=20, favorite_items=[item_pizza, item_cola], gift= the_gift)
    customer_4 = Customer(37, "Ziv", "Cohen", "ziv@gmail.com", "Herzl 83, tel-aviv",
                          customer_type=CustomerType.VIP, customer_discount=15, favorite_items=[item_pizza, item_cola], gift=the_gift)


    order_1 = RegularOrder(1, f"order for {customer_1.first_name}", delivery_address= customer_1.delivery_address, list_items=[item_milk, item_pizza],
                        order_customer=customer_1, order_date= datetime.now(), payment_type=PaymentType.CASH)
    order_2 = VipOrder(2,f"order for {customer_3.first_name}", delivery_address=customer_3.delivery_address, list_items=[item_pizza, item_cola],
                        order_customer=customer_3, order_date=datetime.now(), payment_type=PaymentType.CREDIT_CARD)
    order_3 = VipOrder(3, f"order for {customer_2.first_name}", delivery_address=customer_2.delivery_address,
                       list_items=[item_pizza, item_milk],
                       order_customer=customer_2, order_date=datetime.now(), payment_type=PaymentType.CASH)
    order_4 = VipOrder(4, f"order for {customer_4.first_name}",
                       delivery_address=customer_4.delivery_address, list_items=[item_cola, item_milk],
                       order_customer=customer_4, order_date=datetime.now(), payment_type=PaymentType.CHECK)


    print(customer_1)
    print("*" * 20)
    print(customer_2)
    print("*" * 20)
    print(customer_3)
    print("*" * 20)
    print(customer_4)
    print("-" * 20)
    print()
    print(order_1)
    print("*" * 20)
    print(order_2)
    print("*" * 20)
    print(order_3)
    print("*" * 20)
    print(order_4)
    print("-" * 20)
    print()
    print(order_1.calculate_total_price())
    print("*" * 20)
    print(order_2.calculate_total_price())
    print("*" * 20)
    print(order_3.calculate_total_price())
    print("*" * 20)
    print(order_4.calculate_total_price())
    print("-" * 20)
    print()
    customer_4.take_gift(the_gift)
    customer_4.open_gift()

    customer_2.open_gift()
