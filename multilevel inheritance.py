class Vehicle:
    def drive(self):
        return"Vehicle drives"
class Car(Vehicle):
    def honk(self):
        return"car honks"
class sportscar(Car):
    def accelerate(self):
        return"sportscar accelerates quickly"
a=sportscar()
print(a.drive())
print(a.honk())
print(a.accelerate())
