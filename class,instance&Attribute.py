class student:
    # college_name="Abacus college"
    def __init__(self,name,marks,college):
        self.name=name
        self.marks=marks
        self.college_name=college
        print("Adding new student in Database...")
s1 =student("Shardha",97,"Abacus college")        
print(s1.name,s1.marks,s1.college_name)
    