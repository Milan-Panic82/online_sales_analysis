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
    manager.add_product(Product("TV", 89990, 5))
    manager.add_product(Product("Kabel", 1500, 25))
    manager.add_product(Product("Toster", 4500, 15))
    manager.add_product(Product("Blender", 25000, 8))
    manager.add_product(Product("Fen za kosu", 3500, 30))

  


if __name__ == "__main__":
    main()