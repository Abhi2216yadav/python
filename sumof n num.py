def add_num(a,b):
    return a+b
def sub_num(a,b):
    return a-b
def mul_num(a,b):
    return a*b
def div_num(a,b):
    return a/b
def mol_num(a,b):
    return a%b
print("Select operator:")
print("\n 1).Addition\n 2).Subtraction \n 3).Multiplication\n 4).Division\n 5).Modula")
while(True):
    choice=input("Enter choice (1/2/3/4/5):")

    if choice in ('1','2','3','4','5'):
        try:
            a=float(input("\nEnter First number:"))
            b=float(input("\nEnter second number:"))
        except ValueError:
            print("\nInvalid Input ,Please Inter Valid number")
            continue
        if choice=='1':
            print(a ,"+", b ,"=", add_num(a,b))
        elif choice=='2':
            print(a ,"-", b ,"=", sub_num(a,b))
        elif choice=='3':
            print(a ,"*", b ,"=", mul_num(a,b))
        elif choice=='4':
            print(a ,"/", b ,"=",div_num(a,b))
        elif choice== '5':
            print(a ,"%", b,"=" ,mol_num(a,b))
        next_calculation=input("\nLet`s do next calculation? (yes/no):")

        if next_calculation=="no":
            break
    else:
        print("\nInvalid Input.")





            
