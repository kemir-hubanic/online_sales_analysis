# kreirati instancu ProductManager;
# dodati nekoliko proizvoljnih proizvoda;
# prikazati proizvode i ukupnu vrednost inventara.
from product import Product
from product_manager import ProductManager
from cart import Cart
from random import sample

manager = ProductManager()
manager.add_product(Product("Phone", 800, 4))
manager.add_product(Product("TV", 30, 10))
manager.add_product(Product("Monitor", 200, 2))
manager.add_product(Product("Samsung",1200,6))

manager.display_all_products()
print(manager.total_value())

cart = Cart()
for product in sample(manager.products, 3):
    cart.add_product(product)
    
cart.display_cart()
print("Total cart value:", cart.total_cart_value())