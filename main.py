import tkinter as tk
from datetime import timedelta

class Product:
    """Вид продукции: название и срок годности в днях."""

    def __init__(self, name, shelf_life_days):
        self.name = name
        self.shelf_life_days = shelf_life_days


class StoredProduct:
    """Продукт, поступивший на склад: какой вид и когда поступил."""

    def __init__(self, product, arrival_date):
        self.product = product
        self.arrival_date = arrival_date

    def expiry_date(self):
        """Дата, когда истекает срок годности."""
        return self.arrival_date + timedelta(days=self.product.shelf_life_days)


PRODUCTS = [
    Product("Молоко", 7),
    Product("Кефир", 10),
    Product("Хлеб", 3),
    Product("Сосиски", 25),
    Product("Сметана", 14),
    Product("Йогурт", 30),
]

STORAGE = []

root = tk.Tk()
root.title("Склад скоропортящейся продукции")
root.geometry("820x420")

tk.Label(root, text="Виды продукции", font=("Arial", 12)).grid(row=0, column=0)
tk.Label(root, text="Продукты на складе", font=("Arial", 12)).grid(row=0, column=1)

list_products = tk.Listbox(root, width=35, font=("Arial", 12))
list_products.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")

list_storage = tk.Listbox(root, width=55, font=("Arial", 12))
list_storage.grid(row=1, column=1, padx=10, pady=5, sticky="nsew")

for p in PRODUCTS:
    list_products.insert(tk.END, f"{p.name} ({p.shelf_life_days} дн.)")

root.mainloop()
