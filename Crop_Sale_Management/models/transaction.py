import datetime

class Transaction:
    def __init__(self, txn_id, buyer, seller, crop_name, quantity, total_price, date=None):
        self.txn_id = txn_id
        self.buyer = buyer       # buyer name or ID
        self.seller = seller     # seller name or ID
        self.crop_name = crop_name
        self.quantity = quantity
        self.total_price = total_price
        self.date = date or datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "txn_id": self.txn_id,
            "buyer": self.buyer,
            "seller": self.seller,
            "crop_name": self.crop_name,
            "quantity": self.quantity,
            "total_price": self.total_price,
            "date": self.date
        }

    def __repr__(self):
        return f"<Txn {self.txn_id} | {self.crop_name} x {self.quantity} | {self.total_price}>"
