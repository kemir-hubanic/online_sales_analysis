# 1.Kreirati Python datoteku product.py i implementirati sledeće zahteve.
# Klasa Product
# Sadrži atribute: name, price i quantity.
# Metod za prikaz informacija o proizvodu.
# Metod za ažuriranje količine proizvoda.

class Product:
    
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def display(self):
        print(f"Product {self.name}, price {self.price}, quantity: {self.quantity}")
    
    def change_quantity(self, new_quantity):
        if new_quantity:
            self.quantity = new_quantity
        else:
            print("You didn't enter valid new quantity")