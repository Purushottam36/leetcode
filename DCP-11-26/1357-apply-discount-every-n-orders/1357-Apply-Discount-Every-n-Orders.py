class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_multiplier = (100 - discount) / 100.0
        self.customer_count = 0
        # Map product ID to price for O(1) lookup
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        total = 0.0
        for prod, amt in zip(product, amount):
            total += self.price_map[prod] * amt
            
        if self.customer_count % self.n == 0:
            total *= self.discount_multiplier
            
        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)