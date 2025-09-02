class student:
    def __init__(self,name,marks ):
      self.name=name
      self.marks=marks
      print("Adding new student in Database....")
s1 = student("Abhi",98)      
print(s1.name,s1.marks)
s2 = student("shardha",97)
print(s2.name,s2.marks)