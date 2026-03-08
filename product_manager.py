"""
Modul za upravljanje proizvodima u sistemu online prodaje.
"""

from product import Product


class ProductManager:
    """Klasa za upravljanje listom dostupnih proizvoda."""

    def __init__(self):
        """Inicijalizacija menadžera sa praznom listom proizvoda."""
        self.products = []

    def add_product(self, product: Product) -> None:
        """
        Dodaje proizvod u listu dostupnih proizvoda.

        Args:
            product: Instanca klase Product za dodavanje
        """
        self.products.append(product)

    def display_all_products(self) -> None:
        """Prikazuje sve dostupne proizvode."""
        if not self.products:
            print("Nema dostupnih proizvoda.")
            return
        print("\n--- Dostupni proizvodi ---")
        for product in self.products:
            product.display_info()

    def get_total_value(self) -> float:
        """
        Računa ukupnu vrednost svih proizvoda na zalihi.

        Returns:
            Ukupna vrednost inventara
        """
        return sum(product.price * product.quantity for product in self.products)
    