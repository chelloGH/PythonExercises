class Vehicle:
    def __init__(self,make,model,rental_price_per_day):
        self.make = make
        self.model = model
        self.rental_price_per_day = rental_price_per_day
class Car(Vehicle):
    def __init__(self,make,model,rental_price_per_day,seats,number_of_days):
        super (Car,self).__init__(make,model,rental_price_per_day)
        self.seats = seats
        self.number_of_days = number_of_days
    def get_rental_cost(self,number_of_days):
        rental_cost = self.rental_price_per_day * number_of_days
        return rental_cost
class Motorbike(Vehicle):
    def __init__(self,make,model,rental_price_per_day,engine_capacity,number_of_days):
        super (Motorbike,self).__init__(make,model,rental_price_per_day)
        self.engine_capacity = engine_capacity
        self.number_of_days = number_of_days
    def get_rental_cost(self,number_of_days):
        rental_cost = self.rental_price_per_day * number_of_days
        return rental_cost
veh1 = Vehicle("Minivan","Micro MVP",13500)
print(veh1.make)
print(veh1.model)
print(veh1.rental_price_per_day)
car1 = Car("Audi","Q7",20500,5,5)
print(car1.make)
print(car1.model)
car1.get_rental_cost(5)
print(car1.get_rental_cost(5))
moto1 = Motorbike("Yamaha","YZ125",10500,"155cc",7)
print(moto1.make)
print(moto1.model)
print(moto1.engine_capacity)
moto1.get_rental_cost(7)
print(moto1.get_rental_cost(7))