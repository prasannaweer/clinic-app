# clinic.py — Patient Management System v1.0
# Initialize the global patient list
patients = []

def add_patient(name, age, condition, doctor):
    # Fixed indentation inside the function
    patient = {
        "name": name,
        "age": age,
        "condition": condition,
        "doctor": doctor
    }
    patients.append(patient)
    print(f"Patient {name} added under Dr. {doctor}.")

def view_patients():
    # Added a check in case the list is empty
    if not patients:
        print("No patients found in the system.")
        return
        
    # Fixed indentation for the loop
    for p in patients:
        print(f"Name: {p['name']}, Age: {p['age']}, Condition: {p['condition']}, Doctor: {p['doctor']}")

def main():
    # Call the functions to test the program
    add_patient("Nimal", 35, "Diabetes", "Dr. Silva")
    add_patient("Amali", 28, "Hypertension", "Dr. Perera")
    
    print("\n--- Registered Patients ---")
    view_patients()

# CRITICAL: This line actually runs the code when you execute the script
if __name__ == "__main__":
    main()