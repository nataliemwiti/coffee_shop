class Customer:
    _all = []

    def __init__(self, name):
        self._name = None
        self.name = name
        Customer._all.append(self)

    def __repr__(self):
        return f"Customer(name={self.name!r})"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string.")
        value = value.strip()
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters.")
        self._name = value

    def orders(self):
        from order import Order
        return [o for o in Order._all if o.customer is self]

    def coffees(self):
        coffees = [o.coffee for o in self.orders()]
        return list(dict.fromkeys(coffees))

    def create_order(self, coffee, price):
        from order import Order
        if not hasattr(coffee, "__class__") or coffee.__class__.__name__ != "Coffee":
            raise TypeError("create_order expects a Coffee instance.")
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        from order import Order
        if not hasattr(coffee, "__class__") or coffee.__class__.__name__ != "Coffee":
            raise TypeError("most_aficionado expects a Coffee instance.")
        totals = {}
        for order in Order._all:
            if order.coffee is coffee:
                totals.setdefault(order.customer, 0)
                totals[order.customer] += order.price
        if not totals:
            return None
        return max(totals.items(), key=lambda kv: kv[1])[0]

    @classmethod
    def all_customers(cls):
        return list(cls._all)

    @classmethod
    def clear_all(cls):
        cls._all.clear()