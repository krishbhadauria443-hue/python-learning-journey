#Q6. Simple interest calculator
# Take principal, rate and time as input. Calculate simple interest using SI = P × R × T / 100.

principal = float(input("Enter principal Amount"))
rate = float(input("Enter Rate"))
time = float(input("Enter time"))
SI = principal * rate * time / 100

print("The simple interest is " , SI)