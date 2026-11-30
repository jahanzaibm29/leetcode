class Cashier:
    nextDiscount=0
    currentCustomer=0
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.nextDiscount+= n
        self.itemToPrice = dict(zip(products,prices))
        self.discount = discount
        print(self.itemToPrice)
        print(self.nextDiscount)

        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        subtotal = 0
        self.currentCustomer+=1
        for i in range(len(product)):
            subtotal += self.itemToPrice[product[i]]*amount[i]
        print(subtotal)
        if self.currentCustomer == self.nextDiscount:
            self.nextDiscount += self.n
            return subtotal * ((100-self.discount)/100)
        else:
            return subtotal


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)