def validate_row(row):
    problems = []
    # 1. unpack the row into 5 names
    date, product, quantity, price, _store = row
    # 2. check date
    if date is None:
        problems.append("missing date")
    # 3. check product
    if product is None:
        problems.append("missing product")
    # 4. check quantity
    if quantity is None:
        problems.append("missing quantity")
    elif not isinstance(quantity, (int, float)):
        problems.append("quantity is not a number")
    elif quantity <= 0:
        problems.append("quantity must be positive")
    # 5. check price
    if price is None:
        problems.append("missing price")
    return problems


