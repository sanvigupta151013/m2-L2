def total_calc(tip, bill_amount):
    return tip + bill_amount

bill_amount = int(input("enter your bill amount here: "))
tip_perc = int(input("enter the tip percentage here: "))

tip = tip_perc / 100 * bill_amount
print(tip)

total = total_calc(tip, bill_amount)
print(total)
