from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

machine_is_on = True

MenuItem("espresso",50,0,18,1.5),MenuItem("latte",200,150,24,2.5),MenuItem("cappuccino",250,100,24,3)
main_coffee = Menu()
coffee_order = CoffeeMaker()
money_collector = MoneyMachine()

while machine_is_on:
    customer_choice = input(f"What would you like?({main_coffee.get_items()}): ")

    if customer_choice == "off":
        machine_is_on = False

    elif customer_choice == "report":
        coffee_order.report()

    elif coffee_order.is_resource_sufficient(main_coffee.find_drink(customer_choice)):
        money_collector.make_payment(main_coffee.find_drink(customer_choice).cost)
        coffee_order.make_coffee(main_coffee.find_drink(customer_choice))