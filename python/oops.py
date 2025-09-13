class Car:
    def __init__(self,brand,model):
        self.model = model
        self.__brand = brand

    def get_brand(self):
        return self.__brand + " !"

    


class ElectricCar(Car):
    def __init__(self,brand,model,capacity):
        super().__init__(brand,model)
        self.model= model
        self.capacity= capacity
    
    def display(self):
        return f"{self.get_brand()} {self.model} {self.capacity}"

c1 = ElectricCar("Tesla","S1","75K")
print(c1.display()) 
