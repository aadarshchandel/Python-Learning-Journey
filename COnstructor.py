class Car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
        self.mileage=0 #use default instance attribute
    def drive(self,km):
        self.mileage += km
    def __str__(self):
        return f"{self.brand},{self.model},({self.year} km)"
car1=Car("Toyota","Corolla",2022)
car2=Car("honda","Swift",2024)
car1.drive(150)
car1.drive(50)
print(car1) #uses__str__
print(car2)
print(car1.mileage,car2.mileage)

class Temple:
    def __init__(self,place,colour,year):
        self.place=place
        self.colour=colour
        self.year=year
        self.mileage=0
    def distance(self,km):
        self.mileage+=km
    def __str__(self):
        return f"{self.place},{self.colour},({self.year} km)"
Temp1=Temple("Ujjain","yellow","1000")
Temp1.distance(100)
Temp1.distance(200)
print(Temp1)
print(Temp1.mileage)