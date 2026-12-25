import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta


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

    def is_expiring(self):
        """True, если срок уже истёк или истекает в ближайшие 3 дня."""
        limit = datetime.now() + timedelta(days=3)
        return self.expiry_date() <= limit


root = tk.Tk()
root.title("Склад скоропортящейся продукции")
root.geometry("820x420")

tk.Label(root, text="Виды продукции", font=("Arial", 12)).grid(row=0, column=0)
tk.Label(root, text="Продукты на складе", font=("Arial", 12)).grid(row=0, column=1)

list_products = tk.Listbox(root, width=35, font=("Arial", 12))
list_products.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")

list_storage = tk.Listbox(root, width=55, font=("Arial", 12))
list_storage.grid(row=1, column=1, padx=10, pady=5, sticky="nsew")

btn_check = tk.Button(root, text="ПРОВЕРКА", width=15, bg="orange")
btn_check.grid(row=2, column=0, columnspan=2, pady=10)

PRODUCTS = [
    Product("Молоко", 7),
    Product("Кефир", 10),
    Product("Хлеб", 3),
    Product("Сосиски", 25),
    Product("Сметана", 14),
    Product("Йогурт", 30),
]

STORAGE = []

for p in PRODUCTS:
    list_products.insert(tk.END, f"{p.name} ({p.shelf_life_days} дн.)")



def refresh_storage_list():
    list_storage.delete(0, tk.END)
    for item in STORAGE:
        list_storage.insert(
            tk.END,
            f"{item.product.name}: поступил {item.arrival_date:%d.%m.%Y}, "
            f"истекает {item.expiry_date:%d.%m.%Y}",
        )



def open_date_window(product):
    item = StoredProduct(product, datetime.now())
    STORAGE.append(item)
    refresh_storage_list()

    win = tk.Toplevel(root)
    win.title("Дата поступления")
    win.geometry("330x220")
    win.grab_set()

    tk.Label(win, text=f"Продукт: {product.name}", font=("Arial", 12)).pack(pady=5)
    tk.Label(win, text=f"Срок годности: {product.shelf_life_days} дн.").pack()
    tk.Label(win, text="Дата поступления (ДД.ММ.ГГГГ):").pack(pady=5)

    entry_date = tk.Entry(win, justify="center")
    entry_date.pack()
    entry_date.insert(0, datetime.now().strftime("%d.%m.%Y"))

    def save():
        try:
            item.arrival_date = datetime.strptime(entry_date.get(), "%d.%m.%Y")
        except ValueError:
            messagebox.showerror("Ошибка", "Дата должна быть в формате ДД.ММ.ГГГГ")
            return
        refresh_storage_list()
        win.destroy()

    tk.Button(win, text="Сохранить", command=save).pack(pady=10)

def on_product_click(event):
    if list_products.curselection():
        product = PRODUCTS[list_products.curselection()[0]]
        open_date_window(product)


list_products.bind("<<ListboxSelect>>", on_product_click)


def check_products():
    list_storage.delete(0, tk.END)
    for item in STORAGE:
        if item.is_expiring():
            list_storage.insert(
                tk.END,
                f"{item.product.name}: истекает {item.expiry_date:%d.%m.%Y} - НА УЦЕНКУ",
            )


btn_check.config(command=check_products)

root.mainloop()
