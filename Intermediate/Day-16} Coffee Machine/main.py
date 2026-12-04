from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker= CoffeeMaker()
money_machine = MoneyMachine()

turn_off = False
while turn_off==False:
    print(menu.get_items())
    order=input("What do you want to order?")
    if order== "report":
        coffee_maker.report()
        money_machine.report()
    elif order == "off":
        turn_off=True
    else:
        order_item=menu.find_drink(order)
        print(order_item)
        print(order)
        if coffee_maker.is_resource_sufficient(order_item) and money_machine.make_payment(order_item.cost):
            coffee_maker.make_coffee(order_item)
        else:
            turn_off = True





