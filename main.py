"""
Glavna datoteka za pokretanje sistema online prodaje.
Verzija sa Cart funkcionalnošću (Faza 6 - grana add-cart-functionality).
"""

import random

from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    """Glavna funkcija za demonstriranje funkcionalnosti sistema."""
    # Kreiranje instance ProductManager
    manager = ProductManager()

    # Dodavanje proizvoljnih proizvoda
    manager.add_product(Product("Masina za pranje", 89990, 5))
    manager.add_product(Product("Mis", 1500, 25))
    manager.add_product(Product("Tastatura", 4500, 15))
    manager.add_product(Product("Tablet", 25000, 8))
    manager.add_product(Product("Toster", 3500, 30))

    # Prikaz proizvoda i ukupne vrednosti inventara
    manager.display_all_products()
    print(f"\nUkupna vrednost inventara: {manager.get_total_value():.2f} RSD")

    # Kreiranje instance Cart
    cart = Cart()

    # Dodavanje tri slučajno odabrana proizvoda u korpu
    if len(manager.products) >= 3:
        selected_products = random.sample(manager.products, 3)
        for product in selected_products:
            cart.add_product(product)

    # Prikaz sadržaja korpe i ukupne vrednosti za naplatu
    cart.display_cart()
    print(f"\nUkupna vrednost za naplatu: {cart.get_total_value():.2f} RSD")


if __name__ == "__main__":
    main()