def add_product(product):
    # Indented 4 spaces to be inside the function
    with open("products.txt", "a") as file:
        # Indented another 4 spaces to be inside the "with" block
        file.write(product.get_product_info() + "\n")

def view_products():
    # Indented 4 spaces to be inside the function
    try:
        with open("products.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No products found.")

# --- Quick Test Setup ---
# Creating a simple Product class so the code has something to run against
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
    def get_product_info(self):
        return f"Product: {self.name} | Price: ${self.price}"

# 1. Create a couple of mock products
prod1 = Product("Laptop", 999.99)
prod2 = Product("Coffee Mug", 12.50)

# 2. Add them to the file
add_product(prod1)
add_product(prod2)

# 3. View the file contents
print("--- Current Product List ---")
view_products()

#ISM
