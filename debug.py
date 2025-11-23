from customer import Customer
from coffee import Coffee
from order import Order

Customer.clear_all()
Coffee.clear_all()
Order.clear_all()

alice = Customer("Alice")
bob = Customer("Bob")

latte = Coffee("Latte")
espresso = Coffee("Espresso")

alice.create_order(latte, 3.5)
alice.create_order(latte, 4.0)
bob.create_order(latte, 2.5)
bob.create_order(espresso, 5.0)
alice.create_order(espresso, 6.0)

print("All customers:", Customer.all_customers())
print("All coffees:", Coffee.all_coffees())
print("All orders:", Order.all_orders())

print("Latte num orders:", latte.num_orders())
print("Latte average price:", latte.average_price())

print("Customers who ordered Latte:", latte.customers())
print("Coffees Alice ordered:", alice.coffees())

print("Most aficionado for Latte:", Customer.most_aficionado(latte))
print("Most aficionado for Espresso:", Customer.most_aficionado(espresso))