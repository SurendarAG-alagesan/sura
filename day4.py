print("Electricity bill : ")
city=input("Enter the city name: ")
unit=float(input("Enter the unit: "))
amount=int(input("Enter the value 0"))


if city=="pondicherry":
    if unit<=100:
        print("Free of cost :")
    elif unit<=200:
        a==unit-100
        b==a*0.5
        
        print(" rupees 0.5 per unit:",b)
    elif unit<=300:
        c<=unit-200
        d==c*1
        amount=d+50
        
        print("Rupees 1 per unit",amount)
    elif unit<=400:
        e<=unit-300
        f==e*1.5
        amount=f+100
        
        print("Rupees 1.5 per unit",amount)
    elif unit<=500:
        g<=unit-400
        h==g*2
        amount=h+150
       
        print("Rupees 2 per unit",amount)
    elif unit>=500:
        i<=unit-500
        j==i*2.5
        amount=j+200
        print("Rupees 2.5 per unit ",amount)
    """  if advantage ="yes":
        a==10/100
        print(a)
        print(" Minus 10% for freedom fighter")
        else:
            print("Not applicable for advantage")"""
    
else:
        print("not applicable for any other city")