menu = {
        'cold coffee': 120,
        'hot coffee' : 80,
        'pizza': 200,
        'burger':70,   
}
print ("WELCOME TO OUR CAFE")
print (" cold coffee :120\n hot coffee :80\n pizza:200\n burger: 70")
order_total = 0
item_1=input("enter the name of item ")
if item_1 in menu:
    order_total+= menu[item_1]
    print(f"your order of {item_1} has been added")
else:
    print("item is not available at the moment\nsorry!")
another_order=input("do you want to add another item? (yes/no) ")
if another_order=="yes":
    item_2=input("enter the name of 2nd item ")
    if item_2 in menu:
        order_total +=menu[item_2]
        print(f"your order of {item_1} and {item_2} has been added\n your total bill is {order_total}")
    else:
        print(f"item is not available\n your total bill is {order_total}")
else:
    print(f"your total bill is{order_total}") 