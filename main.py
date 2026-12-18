# kreirati instancu ProductManager;
# dodati nekoliko proizvoljnih proizvoda;
# prikazati proizvode i ukupnu vrednost inventara.
from product import Product
from product_manager import ProductManager
from cart import Cart
from random import sample

manager = ProductManager()
manager.add_product(Product("Laptop", 900, 3))
manager.add_product(Product("Speaker", 45, 8))
manager.add_product(Product("Keyboard", 60, 5))
manager.add_product(Product("Camera", 1100, 2))

manager.display_all_products()
print("Total value: ",manager.total_value())

cart = Cart()
for product in sample(manager.products, 3):
    cart.add_product(product)
    
cart.display_cart()
print("Total cart value:", cart.total_cart_value())