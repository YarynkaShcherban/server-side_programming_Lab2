from person import Person

class Passenger(Person):
    def __init__(self, first_name, last_name, birth_date, passport_number, nationality):
        super().__init__(first_name, last_name, birth_date)
        self.passport_number = passport_number
        self.nationality = nationality
        self.luggage_weight = 0
    
    def add_luggage(self, weight):
        self.luggage_weight += weight
        print(f"{self.first_name} {self.last_name} added {weight}kg luggage (total {self.luggage_weight}kg).")

    def show_passport(self):
        print(f"Passenger {self.first_name} {self.last_name} — Passport: {self.passport_number} ({self.nationality})")