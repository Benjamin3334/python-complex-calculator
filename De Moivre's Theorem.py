import math
print("Welcome to De Moivre's calculator :) !!!")

print("Make sure to give your correct values!!")
 
#Complex Number Input below
a = int(input("What is the real part of the complex number:"))
b = int(input("What is the imaginary part of the complex number:"))

query = input("Are you sure the inputed values are correct? (y/n): ")

if query == "y":
    print(f" {a} + {b}i")
     #To find the Modulus or Magnitude of a complex number
    R = math.hypot(a, b)

    print(f"Modulus = {R}")

#To find the argument of the complex number

    theta = math.degrees(math.atan2(b, a))

    print(f"Argument = {theta} degrees")
    
# The Polar form
    Polar_form = f"{R}(cos({theta}°) + i·sin({theta}°))"
    print(Polar_form)

else:
    print("Restart the program!!")

    



