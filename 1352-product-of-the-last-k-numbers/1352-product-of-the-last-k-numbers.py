class ProductOfNumbers:

    def __init__(self):
        # self.nums=[]
        self.prefix=[1]

    def add(self, num: int) -> None:
        # self.nums.append(num)
        if num == 0: 
            self.prefix=[1]
        else:
            self.prefix.append(self.prefix[-1]*num)

    def getProduct(self, k: int) -> int:
        if k > len(self.prefix)-1:
            return 0
        else:
            prod = self.prefix[-1]//self.prefix[-1-k]
            return prod


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)