import store

failures = 0


def check(name, condition):
    global failures
    if condition:
        print("PASS:", name)
    else:
        print("FAIL:", name)
        failures += 1


cart = []
check("adding an in-stock item succeeds", store.add_to_cart(cart, "Pen") is True)

cart = []
added = store.add_to_cart(cart, "Water Bottle")
check("adding a sold-out item is refused", added is False and cart == [])

cart = []
store.add_to_cart(cart, "Pen")
store.add_to_cart(cart, "Backpack")
check("cart_total matches a hand-computed sum", store.cart_total(cart) == 875)

check("SALE10 gives exactly 10% off", store.apply_discount(875, "SALE10") == 787.5)

check("unknown code leaves total unchanged", store.apply_discount(875, "SAVE20") == 875)
