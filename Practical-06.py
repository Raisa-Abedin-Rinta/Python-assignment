class Cat:
    __name = "Cat"          # encapsulation
    def sound(self): print(self.__name, "Meow")

class Dog:
    def sound(self): print("Dog Woof")

for a in (Cat(), Dog()):    # polymorphism
    a.sound()
