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

LABEL_PREMIUM_THRESHOLD = 3
LABEL_STANDARD_THRESHOLD = 2


def describe_item(name, want="price", discount=None):
    # one function doing many unrelated jobs: price, category, drink check, VAT,
    # and labelling -- dispatched on a string code
    normalized_name = name.lower()
    if want == "price":
        return _get_price(normalized_name, discount)
    if want == "category":
        return _get_category(normalized_name)
    if want == "is_drink":
        return _is_drink(normalized_name)
    if want == "vat":
        return _get_vat(normalized_name)
    if want == "label":
        return _get_label(name, normalized_name)
    return None


def _get_price(name, discount):
    if name not in MENU:
        return 0.0
    price = MENU[name]
    if discount == "student":
        return round(price * 0.8, 2)
    if discount == "staff":
        return round(price * 0.85, 2)
    return price


def _get_category(name):
    if name not in CATEGORY:
        return "unknown"
    return CATEGORY[name]


def _is_drink(name):
    if name not in CATEGORY:
        return False
    return CATEGORY[name] == "drink"


def _get_vat(name):
    if name not in CATEGORY:
        return 0.20
    if CATEGORY[name] == "food":
        return 0.0
    return 0.20


def _get_label(name, normalized_name):
    if normalized_name not in MENU:
        return "Unknown item"
    price = MENU[normalized_name]
    if price > LABEL_PREMIUM_THRESHOLD:
        return name.title() + " (premium)"
    if price > LABEL_STANDARD_THRESHOLD:
        return name.title()
    return name.title() + " (value)"


def getPrice(name):
    """Return the item's price, or 0.0 if the item is not on the menu."""
    return describe_item(name, "price")


def is_drink(name: str = None):
    return describe_item(name, "is_drink")


def category_of(name: str = None):
    return describe_item(name, "category")
