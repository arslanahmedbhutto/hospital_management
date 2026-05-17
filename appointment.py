# appointment.py

class Appointment:

    def __init__(self, patient, doctor, date):
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def display_appointment(self):
        print("\nAppointment Details")
        print("-------------------")
        print(f"Patient: {self.patient.name}")
        print(f"Doctor: {self.doctor.name}")
        print(f"Date: {self.date}")