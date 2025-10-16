class Airport:
    airports_count = 0

    def __init__(self, name, city, country, terminals):
        self.name = name
        self.city = city
        self.country = country
        self.__terminals = terminals
        self.flights = [] 
        Airport.airports_count += 1

    def add_flight(self, flight):
        self.flights.append(flight)

    def get_info(self):
        return f"{self.name} Airport in {self.city}, {self.country} — Terminals: {self.__terminals}"

    def list_flights(self):
        if not self.flights:
            print(f"No flights scheduled from {self.name}.")
        else:
            print(f"Flights from {self.name}:")
            for f in self.flights:
                print(f"  {f.code}: {f.departure.city} → {f.arrival.city} [{f.status}]")

    @staticmethod
    def total_airports():
        return Airport.airports_count