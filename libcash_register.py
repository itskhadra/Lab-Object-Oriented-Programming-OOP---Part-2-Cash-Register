class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    # -------------------------
    #  DISCOUNT PROPERTY
    # -------------------------
    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # -------------------------
    #  ADD ITEM
    # -------------------------
    def add_item(self, item, price, quantity=1):
        # Update total
        self.total += price * quantity

        # Add to items list
        self.items.append(item)

        # Add transaction record
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }
        self.previous_transactions.append(transaction)

    # -------------------------
    #  APPLY DISCOUNT
    # -------------------------
    def apply_discount(self):
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        # Apply discount
        self.total = self.total * (1 - self.discount / 100)

        # Remove last transaction from previous_transactions
        last_transaction = self.previous_transactions.pop()

        # Also remove last item from items list
        if self.items:
            self.items.pop()

    # -------------------------
    #  VOID LAST TRANSACTION
    # -------------------------
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("No transactions to void.")
            return

        last = self.previous_transactions.pop()
        # Deduct from total
        self.total -= last["price"] * last["quantity"]

        # Remove item from items list
        if self.items:
            self.items.pop()
