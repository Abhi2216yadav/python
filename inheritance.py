class car:
    @staticmethod
    def start():
        print("Car started...")
    @staticmethod
    def stop():
        print("Car stoped...")    
class Toyotacar(car): 
    def __init__(self,name):
        self.name= name
car1 =Toyotacar("fartuner")                 
print(car1.name)
print(car1.start())
print(car1.stop())
