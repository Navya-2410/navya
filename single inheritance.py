class Animal:
    def speak(self):
        return "Animal speaks"
class Dog(Animal):
    def bark(self):
        return "Dog barks"
a=Dog()
print (a.speak())
print (a.bark())
