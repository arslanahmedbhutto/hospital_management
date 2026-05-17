# main.py

from hospital import Hospital

import utils.transport
import utils.session
hospital = Hospital()

while True:

    print("\n===== Hospital Management System =====")
    print("1. Add Patient")
    print("2. Add Doctor")
    print("3. View Patients")
    print("4. View Doctors")
    print("5. Book Appointment")
    print("6. View Appointments")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        hospital.add_patient()

    elif choice == "2":
        hospital.add_doctor()

    elif choice == "3":
        hospital.view_patients()

    elif choice == "4":
        hospital.view_doctors()

    elif choice == "5":
        hospital.book_appointment()

    elif choice == "6":
        hospital.view_appointments()

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")