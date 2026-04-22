class A:
    def method_a(self):
        return"method of A"
class B:
    def method_b(self):
        return"method of B"
class C(A):
    def method_c(self):
        return"method of C"
class D(B,C):
    def method_D(self):
        return "method of D"
e=D()
print(e.method_a())
print(e.method_b())
print(e.method_c())
print(e.method_D())


    
