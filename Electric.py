print("Electricity Bill")

city = input("Enter the city name: ")
unit = float(input("Enter the units consumed: "))

if city == "pondicherry":

    if unit <= 100:
        amount = 0
        print("Free of cost")
        
    elif unit <= 200:
        a = unit - 100
        amount = a * 0.5
        print("Electricity bill:", amount, "rupees")

    elif unit <= 300:
        a = unit - 200
        amount = 50 + (a * 1)
        print("Electricity bill:", amount, "rupees")

    elif unit <= 400:
        a = unit - 300
        amount = 150 + (a * 1.5)
        print("Electricity bill:", amount, "rupees")

    elif unit <= 500:
        a = unit - 400
        amount = 300 + (a * 2)
        print("Electricity bill:", amount, "rupees")

    else:
        a = unit - 500
        amount = 500 + (a * 2.5)
        print("Electricity bill:", amount, "rupees")

else:
    print("Not applicable for any other city")