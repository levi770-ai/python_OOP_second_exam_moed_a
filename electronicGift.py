from overrides import overrides

from second_test_python_OOP.gift import Gift


class ElectronicGift(Gift):
    @overrides
    def open_gift(self):
        print("Congratulations! you got a new gift! Enjoy!")