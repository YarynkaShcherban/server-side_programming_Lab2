class Flight:
    def __init__(self, code, departure, arrival, status="scheduled"):
        self.code = code
        self.departure = departure
        self.arrival = arrival
        self.status = status
        self.passengers = []

        departure.add_flight(self)

    def add_passenger(self, passenger):
        self.passengers.append(passenger)
        print(f"Added passenger {passenger.first_name} {passenger.last_name} to flight {self.code}.")

    def update_status(self, new_status):
        self.status = new_status
        print(f"Flight {self.code} status updated to '{self.status}'.")

    def list_passengers(self):
        print(f"Passengers on flight {self.code}:")
        for p in self.passengers:
            print(f"  - {p.first_name} {p.last_name}")