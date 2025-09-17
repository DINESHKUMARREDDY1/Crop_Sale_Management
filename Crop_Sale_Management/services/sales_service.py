from models.transaction import Transaction
from utils.storage import load_data, save_data
from utils.exceptions import OutOfStockError
from services.crop_service import load_crops, save_crops

TRANSACTIONS_FILE = "data/transactions.json"

def load_transactions():
    txns = load_data(TRANSACTIONS_FILE)
    return [Transaction(**t) for t in txns]

def save_transactions(transactions):
    txns_data = [t.to_dict() for t in transactions]
    save_data(TRANSACTIONS_FILE, txns_data)

def process_sale(buyer, seller, crop_id, quantity):
    """Handles crop sale between buyer and seller"""
    crops = load_crops()
    for crop in crops:
        if crop.crop_id == crop_id:
            if crop.quantity < quantity:
                raise OutOfStockError(f"Not enough stock for {crop.name}")
            
            total_price = crop.price * quantity
            crop.quantity -= quantity  # reduce stock

            transactions = load_transactions()
            new_id = max([t.txn_id for t in transactions], default=0) + 1
            txn = Transaction(new_id, buyer, seller, crop.name, quantity, total_price)

            transactions.append(txn)
            save_transactions(transactions)
            save_crops(crops)
            return txn

    raise ValueError("Crop not found!")
