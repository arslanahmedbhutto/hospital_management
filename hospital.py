# hospital.py

from patient import Patient
from doctor import Doctor
from appointment import Appointment

class Hospital:

    def __init__(self):
        self.patients = []
        self.doctors = []
        self.appointments = []

    # Add Patient
    def add_patient(self):

        person_id = input("Enter Patient ID: ")
        name = input("Enter Patient Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        disease = input("Enter Disease: ")

        patient = Patient(person_id, name, age, gender, disease)

        self.patients.append(patient)

        print("Patient Added Successfully")

    # Add Doctor
    def add_doctor(self):

        person_id = input("Enter Doctor ID: ")
        name = input("Enter Doctor Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        specialization = input("Enter Specialization: ")

        doctor = Doctor(person_id, name, age, gender, specialization)

        self.doctors.append(doctor)

        print("Doctor Added Successfully")

    # View Patients
    def view_patients(self):

        if len(self.patients) == 0:
            print("No Patients Found")
            return

        print("\nPatients List")
        print("--------------")

        for patient in self.patients:
            patient.display_info()
            print("----------------")

    # View Doctors
    def view_doctors(self):

        if len(self.doctors) == 0:
            print("No Doctors Found")
            return

        print("\nDoctors List")
        print("-------------")

        for doctor in self.doctors:
            doctor.display_info()
            print("----------------")

    # Book Appointment
    def book_appointment(self):

        if len(self.patients) == 0 or len(self.doctors) == 0:
            print("Patients or Doctors data missing")
            return

        patient_id = input("Enter Patient ID: ")
        doctor_id = input("Enter Doctor ID: ")
        date = input("Enter Appointment Date: ")

        selected_patient = None
        selected_doctor = None

        # Find Patient
        for patient in self.patients:
            if patient.person_id == patient_id:
                selected_patient = patient

        # Find Doctor
        for doctor in self.doctors:
            if doctor.person_id == doctor_id:
                selected_doctor = doctor

        if selected_patient and selected_doctor:

            appointment = Appointment(
                selected_patient,
                selected_doctor,
                date
            )

            self.appointments.append(appointment)

            print("Appointment Booked Successfully")

        else:
            print("Invalid Patient ID or Doctor ID")

    # View Appointments
    def view_appointments(self):

        if len(self.appointments) == 0:
            print("No Appointments Found")
            return

        for appointment in self.appointments:
            appointment.display_appointment()