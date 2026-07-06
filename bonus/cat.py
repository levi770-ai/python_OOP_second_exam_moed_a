
from overrides import overrides

from second_test_python_OOP.bonus.animal import Animal
from second_test_python_OOP.bonus.pet import Pet


class Cat (Animal, Pet):
    def __init__(self, name:str, legs):
        Animal.__init__(self, legs)
        Pet.__init__(self)
        self.name = name

    @overrides
    def get_name(self):
        return self.name

    @overrides
    def set_name(self, name: str):
        self.name = name
        return f"i'm your cat and my name hes been changed to '{self.name}'"

    @overrides
    def play(self):
        cat_game = "soft balls"
        return f"i'm your cat {self.name}, and i love play with {cat_game}."

    @overrides
    def eat(self):
        print(f"i'm your cat {self.name}, and I really like to eat fish.")

    def __str__(self):
        return f"i'm your cat, and my name is '{self.get_name()}'."

