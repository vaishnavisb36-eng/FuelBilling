fuel=input("Enter type of fuel:(Petrol or Diesl)")
quantity=int(input("Enter Quantity in litres:"))
price=float(input("Enter price for per litre:"))

total=quantity*price

print("\n--Fuel Billing Details--")
print("Fuel Type:",fuel)
print("Quantity:",quantity)
print("Total price:",total)