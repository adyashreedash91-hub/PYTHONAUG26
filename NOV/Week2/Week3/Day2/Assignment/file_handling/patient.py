## **Question 10: Hospital Patient Information (JSON)**

# 1. Create a dictionary containing patient information.
# 2. Include patient ID, name, age, disease and doctor name.
# 3. Write the information into `patient_info.json` using `json.dump()`.
# 4. Use `indent=4` for formatting.
# 5. Read the JSON file using `json.load()`.
# 6. Display all patient information.

import json

patient = {
    "patient_id": 101,
    "name": "Rahul",
    "age": 25,
    "disease": "Fever",
    "doctor_name": "Dr. Sharma"
}


file = open("patient_info.json", "w")

json.dump(patient, file, indent=4)

file.close()

print("Patient information saved successfully!")


file = open("patient_info.json", "r")

data = json.load(file)

print("\n===== PATIENT INFORMATION =====")

print("Patient ID:", data["patient_id"])
print("Patient Name:", data["name"])
print("Age:", data["age"])
print("Disease:", data["disease"])
print("Doctor Name:", data["doctor_name"])

file.close()
