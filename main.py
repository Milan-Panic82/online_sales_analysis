"""
Glavna datoteka za pokretanje sistema online prodaje.
"""

from product import Product
from product_manager import ProductManager


def main():
    """Glavna funkcija za demonstriranje funkcionalnosti sistema."""
    # Kreiranje instance ProductManager
    manager = ProductManager()

    # Dodavanje proizvoljnih proizvoda
    manager.add_product(Product("Laptop", 89990, 5))
    manager.add_product(Product("Mis", 1500, 25))
    manager.add_product(Product("Tastatura", 4500, 15))
    manager.add_product(Product("Monitor", 25000, 8))
    manager.add_product(Product("Slusalice", 3500, 30))

    # Prikaz proizvoda i ukupne vrednosti inventara
    manager.display_all_products()
    print(f"\nUkupna vrednost inventara: {manager.get_total_value():.2f} RSD")


if __name__ == "__main__":
    main()