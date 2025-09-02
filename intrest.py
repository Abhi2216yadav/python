p=float(input("\nEnter your Amount :"))
r=float(input("\nEnter the intrest rate :"))
t=float(input("\nEnter total time period :"))
total =p+(p*r*t)/100
print("\nYour simple intrest Extra money=",(p*r*t)/100)
print("\nTotal Amount you have to pay with intrest=",total,"Rupees")
emi=total/(12*t)
print("\nYour mothly EMI is=",emi,"Rupees")