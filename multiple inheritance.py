class Flyer:
    def fly(self):
        return"can fly"
class Swimmer:
    def swim(self):
        return"can swim"
class Duck(Flyer,Swimmer):
    pass
a=Duck()
print(a.fly())
print(a.swim())
