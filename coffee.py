class Coffee:
    _all = []

    def __init__(self, name):
        self._name = None
        self.name = name
        Coffee._all.append(self)

    def __repr__(self):
        return f"Coffee(name={self.name!r})"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string.")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters long.")
        self._name = value

    def orders(self):
        from order import Order
        return [o for o in Order._all if o.coffee is self]

    def customers(self):
        customers = [o.customer for o in self.orders()]
        return list(dict.fromkeys(customers))

    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        orders = self.orders()
        if not orders:
            return None
        return sum(o.price for o in orders) / len(orders)

    @classmethod
    def all_coffees(cls):
        return list(cls._all)

    @classmethod
    def clear_all(cls):
        cls._all.clear()