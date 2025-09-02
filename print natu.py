def bodymassindex(h,w):
    return round(w/(h**2),2)
h=float(input("Enter your height in meter:"))
w=float(input("Enter your weight in kg:"))
bmi=bodymassindex(h,w)
print("Your BMI=",bmi)
if bmi<=18.5:
    print("You are underweight.")
elif 18.5 < bmi <= 24.9:
 print("Your weight is normal.")
elif 25 < bmi <= 39.9:
 print("You are overweight.")
else:
 print("You are obese.")