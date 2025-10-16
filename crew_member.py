from person import Person
from employee import Employee

class CrewMember(Person, Employee):
    def __init__(self, first_name, last_name, birth_date, salary, role):
        Person.__init__(self, first_name, last_name, birth_date)
        Employee.__init__(self, first_name, last_name, role, salary)
        self.role = role

    def assist_passengers(self):
        print(f"Crew member {self.get_full_name()} is assisting passengers on board.")

    def work(self):
        print(f"Crew member {self.get_full_name()} is serving passengers as a {self.role}.")