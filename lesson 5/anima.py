from abc import ABC
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("i can walk")
class snake(animal):
    def move(self):
        print("i can crawl")
class Dog(animal):
    def move(self):
        print("i can bark")
class lion(animal):
    def move(self):
        print("i can roar")
r = human()
r.move()

k = snake()
k.move()

r = Dog()
r.move()

k = lion()
k.move()