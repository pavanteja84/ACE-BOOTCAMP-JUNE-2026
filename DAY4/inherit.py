from abc import ABC

class Animal(ABC):
    def eat(ABC):
        pass
    def sleep(self):
        return "I am sleeping"
class Dog:
    a = Animal()
    print(a.sleep())
    print(a.eat())