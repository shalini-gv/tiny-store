PRODUCTS = [
    {"title": "Notebook", "price": 120, "in_stock": True},
    {"title": "Pen", "price": 25, "in_stock": True},
    {"title": "Backpack", "price": 850, "in_stock": True},
    {"title": "Water Bottle", "price": 300, "in_stock": False},
    {"title": "Pencil", "price": 50, "in_stock": True},
]


def add_to_cart(cart, title):
    for product in PRODUCTS:
        if product["title"] == title:
            if not product["in_stock"]:
                return False
            cart.append(product)
            return True
    return False


def cart_total(cart):
    total = 0
    for product in cart:
        total += product["price"]
    return total


def apply_discount(total, code):
    if code == "SALE10":
        return round(total * 0.9, 2)
    return total
