from overrides import overrides

from second_test_python_OOP.bonus.animal import Animal


class Spider(Animal):
    def __init__(self, legs: int):
        super().__init__(legs)


    @overrides
    def eat(self):
        print("spider eats flying insects, once a week")

