class FrozenInvoice:
    def __init__(self, price, quantity):
        self._price = price
        self._quantity = quantity

    @property
    def price(self):
        return self._price

    @property
    def quantity(self):
        return self._quantity

    @property
    def total(self):
        return self._price * self._quantity


invoice = FrozenInvoice(500, 3)
print("Баға:", invoice.price)
print("Саны:", invoice.quantity)
print("Жалпы сомасы:", invoice.total)
print ("Баға өзгертуге тырысудамыз...")
invoice.price = 600  # Бұл қатеге әкеледі