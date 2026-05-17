# Hospital Management System

A console-based hospital management system implemented in Python using object-oriented programming (OOP).

## Overview

This project provides a simple terminal interface to manage patients, doctors, and appointments.

## Features

- Add patients with ID, name, age, gender, and disease.
- Add doctors with ID, name, age, gender, and specialization.
- View all registered patients.
- View all registered doctors.
- Book appointments between patients and doctors.
- View all booked appointments.

## Project Structure

- `main.py` - Main console loop for user interaction.
- `hospital.py` - `Hospital` class managing patients, doctors, and appointments.
- `patient.py` - `Patient` class inheriting from `Person`.
- `doctor.py` - `Doctor` class inheriting from `Person`.
- `appointment.py` - `Appointment` class for booked appointments.
- `person.py` - `Person` base class.

## Requirements

- Python 3

## Usage

1. Open a terminal in the project folder.
2. Run `python main.py`.
3. Follow the menu prompts to add patients, add doctors, book appointments, and view records.

## Notes

- Data is stored in memory during runtime and is not persisted to disk.
- The system validates patient and doctor IDs when booking appointments.
