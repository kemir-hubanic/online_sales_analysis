# Online Sales Analysis

A Python project for managing products and a customer's shopping cart in an online store. It uses object-oriented programming (classes and objects), and version control is handled with Git and GitHub.

## Project Structure

- `product.py` - the `Product` class
- `product_manager.py` - the `ProductManager` class
- `cart.py` - the `Cart` class
- `main.py` - example usage of the classes
- `.gitignore` - files ignored by Git (`config.json`, `__pycache__/`)

## Classes and Features

### Product
Represents a single product. Attributes: `name`, `price`, `quantity`.

### ProductManager
Manages the list of all available products (`products`).
- `add_product(new_product)` - adds a product to the list
- `display_all_products()` - displays all products
- `total_value()` - total inventory value (price x quantity for every product)
- `remove_product(name)` - removes a product by name

### Cart
Manages the customer's shopping cart (`cart_items`).
- `add_product(new_product)` - adds a product to the cart
- `total_cart_value()` - calculates the total amount to pay
- `display_cart()` - displays the cart contents

## Running the Project

~~~
python main.py
~~~

## Git Workflow

The project was developed using the `add-product-removal` and `add-cart-functionality` branches, including resolving a merge conflict in `main.py`.

## Security

Sensitive data (such as `config.json` with API keys) is excluded from the repository using `.gitignore`.