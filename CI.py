P = float(input("Enter principle amount = "))
R = float(input("Enter rate of interest = "))
T = float(input("Enter time period (in years) = "))
amount = P*(1+R/100)**T
CI = amount - P
print("The total amount is = ",amount)
print("Compound interest is = ",CI)
