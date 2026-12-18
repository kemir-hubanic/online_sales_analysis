# kreirati instancu ProductManager;
# dodati nekoliko proizvoljnih proizvoda;
# prikazati proizvode i ukupnu vrednost inventara.
from product import Product
from product_manager import ProductManager


manager = ProductManager()
manager.add_product(Product("Laptop", 900, 3))
manager.add_product(Product("Speaker", 45, 8))
manager.add_product(Product("Keyboard", 60, 5))
manager.add_product(Product("Camera", 1100, 2))

manager.display_all_products()
print("Total value: ",manager.total_value())