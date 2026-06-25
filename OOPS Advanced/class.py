class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    pass

class Cat(Animal):
    pass

dog = Dog()
cat = Cat()

dog.eat()
cat.eat()