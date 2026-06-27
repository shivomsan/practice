class vehicle:
    def __init__(self,capacity):
        self.capacity = capacity
    def fare(self):
        return self.capacity*100
class bus(vehicle):
    def total_fare(self):
        total = self.capacity*100
        final = total + (10/100)* total
        return final

bus = bus(50)

print("total fare is" , bus.total_fare())
print("fare is" , bus.fare())