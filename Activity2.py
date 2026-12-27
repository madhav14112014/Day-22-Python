class Vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

modelx1 = Vehicle(200, 20)
modelx2 = Vehicle(210, 18)
print("The details of modelx1 are: Max speed:", modelx1.max_speed, " Mileage:", modelx1.mileage)
print("The details of modelx2 are: Max speed:", modelx2.max_speed, " Mileage:", modelx2.mileage)
