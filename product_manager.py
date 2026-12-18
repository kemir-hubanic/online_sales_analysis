# Klasa ProductManager
# Sadrži kao atribut listu svih dostupnih proizvoda.
# Dodavanje proizvoda.
# Prikaz svih proizvoda.
# Prikaz ukupne vrednosti svih proizvoda.
from product import Product

class ProductManager:
    
    def __init__(self):
        self.products = []
        
    def add_product(self, new_product:Product):
        self.products.append(new_product)
    
    def display_all_products(self):
        for product in self.products:
            print(product.name)
    
    def total_value(self):
        tot = 0
        for product in self.products:
            tot += product.price * product.quantity
        return tot

    def remove_product(self, name):
        before = len(self.products)
        self.products = [p for p in self.products if p.name != name]
        return len(self.products) < before