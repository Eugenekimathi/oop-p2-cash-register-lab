#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        if isinstance(discount, int) and 0 <= discount <= 100:
            self._discount = discount
        else:
            print("Not valid discount")
            self._discount = 0

        self.total = 0
        self.items = []
        # Use the exact name expected by the test
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        self.total += price * quantity
        self.items.append(item)
        transaction = {"item": item, "price": price, "quantity": quantity}
        self.previous_transactions.append(transaction)

    def apply_discount(self):
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return
        discount_amount = self.total * (self._discount / 100)
        self.total -= discount_amount
        last_transaction = self.previous_transactions.pop()
        if last_transaction["item"] in self.items:
            self.items.remove(last_transaction["item"])

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("No transaction to void.")
            return
        last_transaction = self.previous_transactions.pop()
        self.total -= last_transaction["price"] * last_transaction["quantity"]
        if last_transaction["item"] in self.items:
            self.items.remove(last_transaction["item"])

