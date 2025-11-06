class Computer:
    def _init_(self):
        self.__maxprice = 900   # Private variable

    def sell(self):       print(f{"selling Price:self.__maxprice}")

    def setMaxPrice(self, price):
        self.__maxprice = price

# Create object
c = Computer()
c.sell()

# Attempt to change the price directly (will not work because __maxprice is private)
c.__maxprice = 1000  
c.sell()

# Using setter function (will work)
c.setMaxPrice(1000)
c.sell()
