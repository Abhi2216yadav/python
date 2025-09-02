class A:
    varsA="welcome to class A"
class B:
    varsB="welcome to class B"
class C(A,B):
    varsC="welcome to class C"
C1 = C    
print(C1.varsC)
print(C1.varsB)     
print(C1.varsA)