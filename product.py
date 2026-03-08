"""
Modul za rad sa proizvodima u sistemu online prodaje.
"""


class Product:
    """Klasa koja predstavlja proizvod sa osnovnim atributima."""

    def __init__(self, name: str, price: float, quantity: int):
        """
        Inicijalizacija proizvoda.

        Args:
            name: Naziv proizvoda
            price: Cena proizvoda
            quantity: Količina na zalihi
        """
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self) -> None:
        """Prikazuje informacije o proizvodu."""
        print(f"Proizvod: {self.name}, Cena: {self.price} RSD, Kolicina: {self.quantity}")

    def update_quantity(self, new_quantity: int) -> None:
        """
        Ažurira količinu proizvoda.

        Args:
            new_quantity: Nova količina proizvoda
        """
        if new_quantity >= 0:
            self.quantity = new_quantity
        else:
            raise ValueError("Kolicina ne moze biti negativna.")