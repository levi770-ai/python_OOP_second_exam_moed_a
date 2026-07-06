from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, legs: int):
        self.__legs = legs

    @property
    def legs(self):
        return self.__legs

    @legs.setter
    def legs(self, num_of_legs):
        self.__legs = num_of_legs

    def walk(self):
        pass

    @abstractmethod
    def eat(self):
        pass