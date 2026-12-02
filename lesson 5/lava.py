from abc import ABC, abstractmethod
class Abcclas(ABC):
    def print(slef, x):
        print("passed value:", x)
    @abstractmethod
    def task(self):
        print("we are inside Absclass")
class test_class(Abcclas):
    def task(self):
        print("we are inside test_class")
test_obj = test_class()
test_obj.task()
test_obj.print(10000000)
