import tkinter
'https://github.com/sabinadzigkaeva517-sudo/sklad.git'
from datetime import datetime, timedelta


class Product:
    def __init__(self, name, shelf_life_days):
        self.name = name
        self.shelf_life_days = shelf_life_days

class StoredProduct:
    def __init__(self, product, arrival_date):
        self.product = product
        self.arrival_date = arrival_date

    def expiry_date(self):
        return self.arrival_date + timedelta(days=self.product.shelf_life_days)

    def is_expiring(self):
        limit = datetime.now() + timedelta(days=3)
        return self.expiry_date() <= limit
