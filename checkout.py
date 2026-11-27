def calculate_total(cart: dict, discount_limit: float = 10) -> tuple[float, float]:
    subtotal = sum(price * qty for price, qty in cart.values())
    if subtotal >= discount_limit:
        total = round(subtotal * 0.9, 2)
    else:
        total = subtotal
    return round(subtotal, 2), round(total, 2)


def print_receipt(cart: dict, discount_limit: float = 10) -> None:
    for item, (price, qty) in cart.items():
        line_total = round(price * qty, 2)
        print(f"{item} {qty} x {price} = {line_total}")

    subtotal, total = calculate_total(cart, discount_limit)
    print(f"Cəmi: {subtotal} AZN")
    print(f"Endirimli: {total} AZN")


if __name__ == "__main__":
    cart = {"alma": (1.5, 6), "çörək": (0.8, 2), "süd": (2.2, 1)}
    print_receipt(cart)