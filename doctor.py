# doctor.py

from person import Person

class Doctor(Person):

    def __init__(self, person_id, name, age, gender, specialization):
        super().__init__(person_id, name, age, gender)
        self.specialization = specialization

    def display_info(self):
        super().display_info()
        print(f"Specialization: {self.specialization}")