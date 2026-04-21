class fish:
    def swim(self):
        return"lives in water"
class frog:
    def swim(self):
        return"lives in water and on land"
class crocodile:
    def swim(self):
        return"it is also a reptile"
def water(h):
    print(h.swim())
a=fish()
b=frog()
c=crocodile()
water(a)
water(b)
water(c)
