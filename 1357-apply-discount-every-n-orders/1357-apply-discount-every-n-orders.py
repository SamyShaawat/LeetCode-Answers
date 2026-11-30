from math import sumprod

class Cashier:
    __slots__ = 'n', 'left', 'rate', 'price'

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = self.left = n
        self.rate = (100 - discount) / 100
        self.price = dict(zip(products, prices)).__getitem__

    def getBill(self, product: List[int], amount: List[int]) -> float:
        bill = sumprod(map(self.price, product), amount)
        self.left -= 1
        if self.left:
            return float(bill)
        self.left = self.n
        return bill * self.rate
