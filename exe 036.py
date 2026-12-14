#Approvinf a Ioan for a house

#Color codes
red = '\033[1;31m'
green = '\033[1;32m'
reset = '\033[0m'

#Requirements
value = float(input("value of the house: R$ "))
wage = float(input("wage of the buyer: R$ "))
financing = int(input("how many years for the financing? "))
installment = value / (financing * 12)
minimun = wage * 0.2
print(f"To pay for a house of {value:.2f} in {financing} years, the monthly installment will be R${installment:.2f}")
if installment > minimun:
    print(f"{red}Financing denied! The installment of R${installment:.2f} exceeds 20% of the buyer's wage.{reset}")
else:
    print(f"{green}Financing APPROVED!{reset}")

