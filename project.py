class BMW:
    def __init__(self, fueltype="Petrol, Diesel", maxspeed=155):
        self.fueltype=fueltype
        self.maxspeed=maxspeed
    def Fuel_type(self):
        print("Fuel: ", self.fueltype)
    def max_speed(self):
        print("Maximum Speed:", self.maxspeed)
class Ferrari:
    def __init__(self, fueltype="Petrol", maxspeed=217):
        self.fueltype=fueltype
        self.maxspeed=maxspeed
        maxspeed=217
    def Fuel_type(self):
        print("Fuel:", self.fueltype)
    def max_speed(self):
        print("Maximum Speed: ", self.maxspeed)

cars=[BMW(), Ferrari()]

for c in cars:
    c.Fuel_type()
    c.max_speed()



