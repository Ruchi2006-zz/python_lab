#Develop an interactive grocery shop billing system
#using Python dictionaries, loops, and conditional statements. The
#program must accept orders from the user, combine from the user, combine
#repeated orders and prepare an itemised bill.

prices = {
"rice": 75,
"oil": 185,
"sugar": 120,
"milk": 95,
"egg": 12,
"flour": 65,
"salt": 40,
"lentil": 130,
"potato": 45,
"onion": 80,
"tea": 250,
"coffee": 450,
"biscuit": 50,
"soap": 70,
"shampoo": 180
}

print(prices)

order={}

n = int(input("How many order entries? "))
for i in range(0, n, 1):
    prod_name = input(f"Enter product {i+1}: ").strip().lower()
    quantity = int(input("Enter quantity: "))

    if prod_name in prices:
        if quantity>0:
            order[prod_name]= order.get(prod_name, 0) + quantity

        else:
            print("Check the quantity inputted.")
            continue
    else:
        print(f"{prod_name} is unavailable currently.")


print(f"Final order: {order}")

bill = {}
subtotal = 0

for prod_name, quantity in order.items():
    unit_price = prices[prod_name]
    item_total = quantity*unit_price
    subtotal += item_total

    bill[prod_name]={
        "quantity": quantity,
        "unit_price": unit_price,
        "total": item_total
    }

discount = 0.05*subtotal if (subtotal>=1000) else 0
VAT = 0.02*(subtotal-discount)
final = subtotal - discount + VAT

print("\n================ GROCERY SHOP BILL ================")
print(f"{'Item':<12}{'Quantity':<10}{'Unit Price':<12}{'Total':<10}")

for item, details in bill.items():
    print(f"{item:<12}{details['quantity']:<10}{details['unit_price']:<12.2f}{details['total']:<10.2f}")

print("--------------------------------------------------")
print(f"Subtotal:       Tk {subtotal:.2f}")
print(f"Discount (5%):  Tk {discount:.2f}")
print(f"VAT (2%):       Tk {VAT:.2f}")
print(f"Final amount:   Tk {final:.2f}")
print("==================================================")
