# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 2
# Question: 2.1

"""Modular Retail Inventory & Billing System (driver script)
Run:  python q2_1_billing_main.py   (keep billing_utils.py in the same folder)
"""
import math
from datetime import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook",      "price": 60.0,   "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack",      "price": 120.0,  "stock": 50,  "category": "Stationery"},
    "P201": {"name": "Rice 5kg",      "price": 350.0,  "stock": 30,  "category": "Grocery"},
    "P202": {"name": "Cooking Oil",   "price": 180.0,  "stock": 40,  "category": "Grocery"},
    "P301": {"name": "USB Cable",     "price": 299.0,  "stock": 25,  "category": "Electronics"},
    "P302": {"name": "Headphones",    "price": 1499.0, "stock": 10,  "category": "Electronics"},
}
promo_categories = {"Electronics", "Beverages"}      # set of promotional categories


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<14}{'Category':<13}{'Price':>9}{'Stock':>7}")
    for code, item in inventory.items():
        print(f"{code:<7}{item['name']:<14}{item['category']:<13}{item['price']:>9.2f}{item['stock']:>7}")


def shop():
    cart = []                                      # list of (code, qty)
    while True:
        code = input("\nEnter product code (or 'done'): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("  Unknown product code.")
            continue
        try:
            qty = int(input("  Quantity: "))
        except ValueError:
            print("  Quantity must be a number.")
            continue
        if qty <= 0 or qty > inventory[code]["stock"]:
            print(f"  Invalid quantity (in stock: {inventory[code]['stock']}).")
            continue
        cart.append((code, qty))
        inventory[code]["stock"] -= qty
        print(f"  Added {qty} x {inventory[code]['name']}")
    return cart


def print_invoice(cart):
    bill = bu.calculate_bill(cart, inventory)
    cats = bu.unique_categories(cart, inventory)
    print("\n" + "=" * 52)
    print("               RETAIL STORE INVOICE")
    print("  Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    print(f"{'Item':<16}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    for code, qty in cart:
        it = inventory[code]
        print(f"{it['name']:<16}{qty:>5}{it['price']:>10.2f}{it['price'] * qty:>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<31}{bu.format_money(bill['subtotal']):>21}")
    print(f"{'Discount (' + str(int(bill['disc_rate'] * 100)) + '%)':<31}{'- ' + bu.format_money(bill['discount']):>21}")
    print(f"{'GST (18%)':<31}{bu.format_money(bill['gst']):>21}")
    print(f"{'GRAND TOTAL (rounded up)':<31}{bu.format_money(bill['total']):>21}")
    print("=" * 52)
    print("Unique categories purchased:", sorted(cats))
    print("Promotional categories bought:", sorted(cats & promo_categories) or "None")
    print("Promotional categories NOT bought:", sorted(promo_categories - cats))
    print("Rounding check (math.ceil):", math.ceil(bill["total"]))


def main():
    show_inventory()
    cart = shop()
    if not cart:
        print("Cart is empty. Nothing to bill.")
        return
    print_invoice(cart)


if __name__ == "__main__":
    main()
