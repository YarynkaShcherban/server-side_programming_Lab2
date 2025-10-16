from datetime import date
from airport import Airport
from employee import Pilot, Technician
from passenger import Passenger
from flight import Flight
from crew_member import CrewMember

if __name__ == "__main__":
    kyiv_airport = Airport("Boryspil", "Kyiv", "Ukraine", 3)
    paris_airport = Airport("Charles de Gaulle", "Paris", "France", 4)

    pilot = Pilot("Andriy", "Scott", 5000, 1200)
    tech = Technician("Ihor", "Koval", 3000, "Engine systems")
    crew = CrewMember("Olena", "Bondar", date(1990, 6, 10), 2500, "Flight attendant")

    passenger1 = Passenger("Oksana", "Shevchenko", date(1995, 3, 15), "AA123456", "Ukrainian")
    passenger2 = Passenger("Pierre", "Pilloa", date(1988, 7, 21), "FR987654", "French")
    passenger3 = Passenger("Olya", "Shcherban", date(1994, 8, 15), "AD345678", "British")
    passenger4 = Passenger("Ostap", "Burdyk", date(1990, 2, 31), "MK456123", "Ukrainian")
    passenger5 = Passenger("Roman", "Rankosh", date(1993, 9, 10), "RK765234", "French")

    flight = Flight("PS101", kyiv_airport, paris_airport)

    print(kyiv_airport.get_info())
    print("\n")
    pilot.work()
    tech.repair_plane("Boeing 737")
    print("\n")
    flight.add_passenger(passenger1)
    flight.add_passenger(passenger2)
    flight.add_passenger(passenger3)
    flight.add_passenger(passenger4)
    flight.add_passenger(passenger5)
    passenger1.add_luggage(18)
    passenger3.add_luggage(13)
    passenger4.add_luggage(10)
    print("\n")
    flight.update_status("boarding")
    pilot.fly(flight)
    tech.inspect_plane("Boeing 737")
    crew.assist_passengers()
    flight.update_status("landed")
    kyiv_airport.list_flights()
    print("\n")
    passenger1.show_passport()
    print(f"Total airports in system: {Airport.total_airports()}")

    for emp in [pilot, tech]:
        emp.work()