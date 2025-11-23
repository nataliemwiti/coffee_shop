class Order:
    _all = []

    def __init__(self, customer, coffee, price):
        self._customer = None
        self._coffee = None
        self._price = None

        self.customer = customer
        self.coffee = coffee
        self.price = price

        Order._all.append(self)

    def __repr__(self):
        return f"Order(customer={self.customer!r}, coffee={self.coffee!r}, price={self.price})"

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, value):
        if not hasattr(value, "__class__") or value.__class__.__name__ != "Customer":
            raise TypeError("Order.customer must be a Customer instance.")
        self._customer = value

    @property
    def coffee(self):
        return self._coffee

    @coffee.setter
    def coffee(self, value):
        if not hasattr(value, "__class__") or value.__class__.__name__ != "Coffee":
            raise TypeError("Order.coffee must be a Coffee instance.")
        self._coffee = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        try:
            price = float(value)
        except (TypeError, ValueError):
            raise TypeError("Order.price must be a number.")
        if not (1.0 <= price <= 10.0):
            raise ValueError("Order.price must be between 1.0 and 10.0.")
        self._price = price

    @classmethod
    def all_orders(cls):
        return list(cls._all)

    @classmethod
    def clear_all(cls):
        cls._all.clear()