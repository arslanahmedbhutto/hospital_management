# patient.py

from person import Person

class Patient(Person):

    def __init__(self, person_id, name, age, gender, disease):
        super().__init__(person_id, name, age, gender)
        self.disease = disease

    def display_info(self):
        super().display_info()
        print(f"Disease: {self.disease}")