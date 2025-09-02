class car():
    def __init__(self,type):
        self.type=type
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped..")
class Toyotacar(car):            
    def __init__(self,name,type):
        super( ).__init__(type )
        self.name=name
        super().start() 
        super().stop() 
car1 =Toyotacar("ola","electric")    
print(car1.type)
