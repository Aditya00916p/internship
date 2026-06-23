class product:
    def __init__(self,p_id,p_name,price,category):
        self.p_id=p_id
        self.p_name=p_name
        self.price=price
        self.category=category

    def display_product(self):
        print("enter the product_id:-",self.p_id)
        print("enter the product name :-",self.p_name)
        print("enter the product price :-",self.price)
        print("enter the product category :-",self.category)
    

class cartiteam:
    def __init__(self,product,quantity):
        self.product=product
        self.quantity=quantity

    def cal_item_total(self):
        return self.product.price*self.quantity
    

class shoppingcart:
    def __init__(self):
        self.c_items=[]

    def add_product(self,product,quantity):
        c_items=cartiteam(product,quantity)
        self.c_items.append(c_items)
        print("product is successfully added.. ")

    def update_quantity(self):
        product_id=int(input("enter the product id for update.."))
        for item in self.c_items:
            if item.product.p_id==product_id:
                new_quantity=int(input("enter the new quantity :-"))
                item.quantity=new_quantity
                print("quantity is updated successfully ...")
                return
        print("product does not found!!")

    def remove_product(self):
        r_product=int(input("enter the product id to remove the product :-"))
        for item in self.c_items:
            if item.product.p_id==r_product:
                self.c_items.remove(item)
                print("product is successfully remove..")
                return
            
        print("product does not found!!")

    def viwe_cart(self):
        if len(self.c_items) == 0:
            print("!! the cart is empty !!")
            return
        print("\n cart items ")
         
        for item in self.c_items:
            print("product id is :",item.product.p_id)
            print("product name is :",item.product.p_name)
            print("product price is :",item.product.price)
            print("product category :",item.product.category)
            print("product quantity is :",item.quantity)
            print("item total :",item.cal_item_total())


    def cal_total(self):
        total=0
        for item in self.c_items:
            total+=item.cal_item_total()
            return total
        
    def discount(self):
        total=self.cal_total()

        if total>10000:
            dis=total*0.15
        elif total>5000:
            dis=total*0.10
        else:
            dis=0

        return dis
    
    def generate_invoice(self):
        total=self.cal_total()
        dis=self.discount()
        final_ammount=total-dis


        print("  __invoice__  ")

        for item in self.c_items:
            print(item.product.p_name,"new_quantity:-",item.quantity,"total:-",item.cal_item_total())

        print("\n subtotal is :",total)
        print("discount is :",dis)
        print("final ammount is :",final_ammount)


cart=shoppingcart()

while True:
    print("\n *** shopping menu cart *** ")
    print("(i) add_product")
    print("(ii) update_quantity")
    print("(iii) remove product") 
    print("(iv) viwe cart")
    print("(v) generate invoice")
    print("(vi) exit to menu")

    choice=int(input("enter your choice :-"))

    match choice:
        case 1:
            product__id=int(input("enter the product id :- "))
            product__name=input("enter the product name :-")
            product__price=int(input("enter the product price :-"))
            product__quantity=int(input("enter the product quantity :-"))
            product__category=input("enter the product category :-")
        
            product1=product(product__id,product__name,product__price,product__category)
            cart.add_product( product1,product__quantity)

        case 2:
            cart.update_quantity()

        case 3:
            cart.remove_product()

        case 4:
            cart.viwe_cart()

        case 5:
            cart.generate_invoice()

        case 6:
            print("thanks")
            break
        case 7:
            print(" !!.invalid your choice.!! ")

