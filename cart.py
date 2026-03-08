"""
Modul za upravljanje korpom kupca u sistemu online prodaje.
"""


class Cart:
    """Klasa za upravljanje korpom kupca."""

    def __init__(self):
        """Inicijalizacija korpe sa praznom listom proizvoda."""
        self.cart_items = []

    def add_product(self, product) -> None:
        """
        Dodaje proizvod u korpu.

        Args:
            product: Instanca klase Product za dodavanje u korpu
        """
        self.cart_items.append(product)

    def get_total_value(self) -> float:
        """
        Računa ukupnu vrednost korpe, tj. iznos za naplatu.

        Returns:
            Ukupni iznos za naplatu
        """
        return sum(product.price for product in self.cart_items)

    def display_cart(self) -> None:
        """Prikazuje sadržaj korpe."""
        if not self.cart_items:
            print("Korpa je prazna.")
            return
        print("\n--- Sadrzaj korpe ---")
        for product in self.cart_items:
            print(f"  - {product.name}: {product.price} RSD")