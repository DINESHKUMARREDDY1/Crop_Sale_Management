from services.sales_service import load_transactions

def generate_report():
    """Generate profit/loss report"""
    txns = load_transactions()
    total_sales = sum(t.total_price for t in txns if t.buyer == "Customer")
    total_purchase = sum(t.total_price for t in txns if t.buyer == "Management")

    profit = total_sales - total_purchase

    return {
        "total_sales": total_sales,
        "total_purchase": total_purchase,
        "profit": profit
    }
