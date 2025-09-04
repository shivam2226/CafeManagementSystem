menu = {
    "Pizza" : 150,
    "Sandwich" : 70,
    "Burger" : 60,
    "French Fries" : 75,
    "Dosa" : 100,
    "Pasta" : 105,
    "Mocktail" : 50,
    "Rolls" : 85,
    "Shakes" : 70,
}

bill = 0
tot_bill = 0
bill_detail = {}

for item in menu:
    print(item , " : " , menu[item])

while True:
    order = input("Please write what do you want to order or write done if ordering completed :\n")
    if order == "done":
        break
    elif order in menu:
        quantity = int(input("Enter the qunatity of item : "))
        bill_detail[order] = quantity
    else:
        print("Please enter a valid item")
    
for item in bill_detail:
    item_cost = bill_detail[item] * menu[item]
    item_bill = bill + item_cost
    tot_bill += item_bill
    print(f"{item.ljust(10)}\t {bill_detail[item]}\t {item_bill}")
print()

print("Total Bill with GST is :",(tot_bill + (tot_bill*0.18)))
