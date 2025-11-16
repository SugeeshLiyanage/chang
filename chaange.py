amount = float(input("enter the price of the item: "))
money = float(input("enter your money for change: "))
total = money - amount
taxd = input("do you want to add taxes for change? ")
if taxd == 'yes':
    total = total + 2.00
    print(taxd)
else:
    print(total)