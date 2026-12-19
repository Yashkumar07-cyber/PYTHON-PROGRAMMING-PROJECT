# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 2
# Question: 2.1

"""Helper module for the Retail Inventory & Billing System"""
import math

GST_RATE = 0.18


def tiered_discount_rate(subtotal):
    """Tiered discount: >=5000 -> 15%, >=2000 -> 10%, >=1000 -> 5%, else 0."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_bill(cart, inventory):
    """cart: list of (code, qty). Returns dict with all bill amounts."""
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    disc_rate = tiered_discount_rate(subtotal)
    discount = subtotal * disc_rate
    taxable = subtotal - discount
    gst = taxable * GST_RATE
    total = math.ceil(taxable + gst)           # round up to next rupee
    return {"subtotal": subtotal, "disc_rate": disc_rate, "discount": discount,
            "gst": gst, "total": total}


def unique_categories(cart, inventory):
    """Set of unique categories purchased."""
    return {inventory[c]["category"] for c, _ in cart}


def format_money(x):
    return f"Rs. {x:,.2f}"
