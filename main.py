# kreirati instancu ProductManager;
# dodati nekoliko proizvoljnih proizvoda;
# prikazati proizvode i ukupnu vrednost inventara.
from product import Product
from product_manager import ProductManager
from cart import Cart
from random import sample

manager = ProductManager()
manager.add_product(Product("Mouse", 25, 15))
manager.add_product(Product("Tablet", 450, 3))
manager.add_product(Product("Charger", 20, 25))
manager.add_product(Product("Webcam", 80, 6))

cart = Cart()
for product in sample(manager.products, 3):
    cart.add_product(product)
    
cart.display_cart()
print("Total cart value:", cart.total_cart_value())