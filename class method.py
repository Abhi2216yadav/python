class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def welcome(self):
        print("welcome student",self.name)
    def get_marks(self):
        return self.marks
s1=student("Abhay",97) 
s1.welcome()
print("Marks =",s1.get_marks())
         