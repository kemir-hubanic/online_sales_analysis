class Cart:
    
    def __init__(self):
        self.cart_items = []
    
    def add_product(self, new_product):
        self.cart_items.append(new_product)
    
    def total_cart_value(self):
        tot = 0
        for item in self.cart_items:
            tot += item.price*item.quantity
        return tot
    
    def display_cart(self):
        print("Items in cart: ")
        for item in self.cart_items:
            print(f"{item.name} | ",end=" ")
        print("\n")
