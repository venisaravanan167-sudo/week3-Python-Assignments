class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


class Bill:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_bill(self):
        total = 0

        print("\n----------- BILL -----------")
        print("Product\tPrice\tQuantity\tTotal")

        for p in self.products:
            amount = p.total_price()
            total += amount

            print(f"{p.name}\t{p.price}\t{p.quantity}\t\t{amount}")

        tax = total * 0.05
        grand_total = total + tax

        print("----------------------------")
        print("Total Amount:", total)
        print("Tax (5%):", tax)
        print("Final Bill:", grand_total)
        print("----------------------------")


bill = Bill()

p1 = Product("Pen", 10, 5)
p2 = Product("Book", 50, 2)
p3 = Product("Pencil", 5, 4)

bill.add_product(p1)
bill.add_product(p2)
bill.add_product(p3)

bill.display_bill()