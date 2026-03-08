# Online Sales Analysis

Projekat za analizu i upravljanje online prodajom, implementiran u Pythonu koristeći objektno-orijentisano programiranje.

## Opis projekta

Sistem omogućava upravljanje proizvodima, inventarom i korpom kupca. Kreiran je u edukativne svrhe radi demonstracije OOP principa i Git verzionisanja.

## Klase i funkcionalnosti

### Product (product.py)
- **Atributi:** `name` (naziv), `price` (cena), `quantity` (količina)
- **Metodi:**
  - `display_info()` - prikazuje informacije o proizvodu
  - `update_quantity(new_quantity)` - ažurira količinu proizvoda

### ProductManager (product_manager.py)
- **Atribut:** `products` - lista dostupnih proizvoda
- **Metodi:**
  - `add_product(product)` - dodaje proizvod u inventar
  - `remove_product_by_name(name)` - uklanja proizvod prema imenu
  - `display_all_products()` - prikazuje sve dostupne proizvode
  - `get_total_value()` - računa ukupnu vrednost inventara

### Cart (cart.py)
- **Atribut:** `cart_items` - lista proizvoda u korpi
- **Metodi:**
  - `add_product(product)` - dodaje proizvod u korpu
  - `get_total_value()` - računa ukupni iznos za naplatu
  - `display_cart()` - prikazuje sadržaj korpe

## Pokretanje

```bash
python main.py
```

## Struktura projekta

```
online_sales_analysis/
├── product.py           # Klasa Product
├── product_manager.py   # Klasa ProductManager
├── cart.py              # Klasa Cart
├── main.py              # Glavna aplikacija
├── config.json          # Konfiguracija (ignorisana u Git)
├── .gitignore
└── README.md
```