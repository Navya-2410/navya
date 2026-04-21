class aiml:
    def hello(self):
        return"this is 1st parent class"
class cse:
    def hello(self):
        return"this is 2nd parent class"
class aids:
    def hello(self):
        return"this is 3rd parent class"
def btech(h):
    print(h.hello())
a=aiml()
b=cse()
c=aids()
btech(a)
btech(b)
btech(c)
