# kreirati instancu ProductManager;
# dodati nekoliko proizvoljnih proizvoda;
# prikazati proizvode i ukupnu vrednost inventara.
from product import Product
from product_manager import ProductManager


manager = ProductManager()
manager.add_product(Product("Laptop", 1000, 2))
manager.add_product(Product("Mouse", 20, 5))
manager.add_product(Product("Tablet", 50, 3))

manager.display_all_products()
print("Total value: ",manager.total_value())