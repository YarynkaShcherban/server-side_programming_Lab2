class Employee:
    def __init__(self, first_name, last_name, position, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.position = position
        self.__salary = salary

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_salary(self):
        return self.__salary

    def work(self):
        print(f"{self.get_full_name()} is working as {self.position}.")


class Pilot(Employee):
    def __init__(self, first_name, last_name, salary, flight_hours):
        super().__init__(first_name, last_name, "Pilot", salary)
        self.flight_hours = flight_hours

    def fly(self, flight):
        print(f"Pilot {self.get_full_name()} is flying flight {flight.code} to {flight.arrival.city}.")
        flight.update_status("in flight")
        self.flight_hours += 2

    def work(self):
        print(f"Pilot {self.get_full_name()} is checking instruments before takeoff.")


class Technician(Employee):
    def __init__(self, first_name, last_name, salary, specialization):
        super().__init__(first_name, last_name, "Technician", salary)
        self.specialization = specialization

    def repair_plane(self, plane_model):
        print(f"Technician {self.get_full_name()} repaired the {plane_model} ({self.specialization}).")

    def inspect_plane(self, plane_model):
        print(f"Technician {self.get_full_name()} inspected the {plane_model} — All systems nominal.")

    def work(self):
        print(f"Technician {self.get_full_name()} is maintaining ground equipment.")