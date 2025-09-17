from utils.exceptions import InvalidInputError

def validate_crop_name(name):
    if not name or not name.strip():
        raise InvalidInputError("Crop name cannot be empty")
    return name.strip()

def validate_quantity(quantity):
    if quantity <= 0:
        raise InvalidInputError("Quantity must be greater than 0")
    return quantity

def validate_price(price):
    if price <= 0:
        raise InvalidInputError("Price must be greater than 0")
    return price
