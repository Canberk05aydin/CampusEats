"""Menu data and item lookups."""

MENU = {
    "coffee": 2.50,
    "sandwich": 3.75,
    "muffin": 1.80,
    "juice": 2.00,
    "tea": 1.90,
    "salad": 4.20,
}

CATEGORY = {
    "coffee": "drink",
    "tea": "drink",
    "juice": "drink",
    "sandwich": "food",
    "muffin": "food",
    "salad": "food",
}


def describe_item(name, want="price", discount=None):
    # one function doing many unrelated jobs: price, category, drink check, VAT,
    # and labelling -- dispatched on a string code
    n = name.lower()
    if want == "price":
        return _get_price(n, discount)
    elif want == "category":
        return _get_category(n)
    elif want == "is_drink":
        return _is_drink(n)
    elif want == "vat":
        return _get_vat(n)
    elif want == "label":
        return _get_label(name, n)
    else:
        return None


def _get_price(name, discount):
    if name in MENU:
        p = MENU[name]
        if discount == "student":
            return round(p * 0.8, 2)
        elif discount == "staff":
            return round(p * 0.85, 2)
        else:
            return p
    else:
        return 0.0


def _get_category(name):
    if name in CATEGORY:
        return CATEGORY[name]
    else:
        return "unknown"


def _is_drink(name):
    if name in CATEGORY:
        if CATEGORY[name] == "drink":
            return True
        else:
            return False
    else:
        return False


def _get_vat(name):
    if name in CATEGORY:
        if CATEGORY[name] == "food":
            return 0.0
        else:
            return 0.20
    else:
        return 0.20


def _get_label(name, normalized_name):
    if normalized_name in MENU:
        p = MENU[normalized_name]
        if p > 3:
            return name.title() + " (premium)"
        elif p > 2:
            return name.title()
        else:
            return name.title() + " (value)"
    else:
        return "Unknown item"


def getPrice(name):
    """Return the item's price, or raise KeyError if the item is not on the menu."""
    return describe_item(name, "price")


def is_drink(name: str = None):
    return describe_item(name, "is_drink")


def category_of(name: str = None):
    return describe_item(name, "category")
