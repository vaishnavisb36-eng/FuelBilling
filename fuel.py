fuel=input("Enter type of fuel:(Petrol or Diesel)")
quantity=int(input("Enter Quantity in litres:"))
price=float(input("Enter price for per litre:"))
if fuel=="Petrol":
    ethanol=quantity+0.3
    print("30 percent of Ethanol is added")

else:
    print("No addition of Ethanol")
    exit()

    total=quantity*price

    print("\n---Updated Fuel Billing Details---")
    print("Fuel Type:",fuel)
    print("Quantity:",quantity)
    print("Total price:",total)
    print("Hello:")


total=quantity*price

print("\n--Fuel Billing Details--")
print("Fuel Type:",fuel)
print("Quantity:",quantity)
print("Total price:",total)