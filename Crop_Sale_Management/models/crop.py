class Crop:
    def __init__(self, crop_id, name, quantity, price):
        self.crop_id = crop_id
        self.name = name
        self.quantity = quantity
        self.price = price

    def to_dict(self):
        return {
            "crop_id": self.crop_id,
            "name": self.name,
            "quantity": self.quantity,
            "price": self.price
        }

    def __repr__(self):
        return f"<Crop {self.name} | Qty: {self.quantity} | Price: {self.price}>"
