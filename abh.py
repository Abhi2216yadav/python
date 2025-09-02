#Nested dict
student={
    "name":"abhi",
    "subject":{
        "phy":91,
        "math":96,
        "elec":94,
    },
     "pra":{
            "phy1":87,
            "Elec":97,
        }
}
new_update={"name":"abhay","age":19}
student.update(new_update)
print(student.update())
 