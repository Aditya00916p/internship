class Product:
    def __init__(self,product_id,product_name,price,category):
        self.product_id=product_id
        self.product_name=product_name
        self.price=price
        self.category=category
        
    def display_product(self):
        print(f"Product id is:{self.product_id}")
        print(f"Product name is:{self.product_name}")
        print(f"Product price is:{self.price}")
        print(f"Product category is:{self.category}")

class cart_item:
    def __init__(self,product,quantity):
        self.product=product
        self.quantity=quantity
    def calculate_item_total(self):
        return self.product.price * self.quantity

class shopping_cart:
    def __init__(self):
        self.items=[]
    def add_product(self,product,quantity):
        self.items.append(cart_item(product,quantity))
    def remove_product(self):
        pname = int(input("Enter Product name to remove: "))
        for item in self.items:
            if item.product.product_name == pname:
                self.items.remove(item)
                print("Product removed successfully!!!")
            else:
                print("product not found!!!")
    def view_cart(self):
        if len(self.items)==0:
            print("Cart is empty!")
            return
        print("\n** CART ITEMS **")
        for item in self.items:
            print("Product ID:", item.product.product_id)
            print("Product Name:", item.product.product_name)
            print("Price:", item.product.price)
            print("Category:", item.product.category)
            print("Quantity:", item.quantity)
            print("Item Total:", item.calculate_item_total())
    def calculate_total(self):
        return sum(item.calculate_item_total() for item in self.items)

    def apply_discount(self, total):
        if total>10000:
            return total * 0.15
        elif total>5000:
            return total*0.10
        return 0

    def generate_invoice(self):
        subtotal=self.calculate_total()
        discount=self.apply_discount(subtotal)
        final_amount=subtotal-discount

        print("\nInvoice")
        print(" " * 40)
        self.view_cart()
        print(" " * 40)
        print(f"Subtotal={subtotal}")
        print(f"Discount={discount}")
        print(f"Final Amount={final_amount}")


laptop= Product(123,"Laptop",50000,"Electronics")
mouse= Product(143,"Mouse",500,"Accessories")
keyboard=Product(789,"Keyboard",1500,"Accessories")

c=shopping_cart()
c.add_product(laptop,1)
c.add_product(mouse,2)
c.add_product(keyboard,1)
c.generate_invoice()