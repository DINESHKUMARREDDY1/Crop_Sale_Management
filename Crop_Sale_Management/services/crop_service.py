import json
import os
from models.crop import Crop
from utils.storage import load_data, save_data
from utils.validations import validate_crop_name, validate_quantity, validate_price

CROPS_FILE = "data/crops.json"

def load_crops():
    crops_data = load_data(CROPS_FILE)
    return [Crop(**c) for c in crops_data]

def save_crops(crops):
    crops_data = [c.to_dict() for c in crops]
    save_data(CROPS_FILE, crops_data)

def add_crop(name, quantity, price):
    name = validate_crop_name(name)
    quantity = validate_quantity(quantity)
    price = validate_price(price)

    crops = load_crops()
    new_id = max([c.crop_id for c in crops], default=0) + 1
    crop = Crop(new_id, name, quantity, price)

    crops.append(crop)
    save_crops(crops)
    return crop

def list_crops():
    return load_crops()

def update_crop(crop_id, quantity=None, price=None):
    crops = load_crops()
    for crop in crops:
        if crop.crop_id == crop_id:
            if quantity is not None:
                crop.quantity = validate_quantity(quantity)
            if price is not None:
                crop.price = validate_price(price)
            save_crops(crops)
            return crop
    raise ValueError("Crop not found!")
