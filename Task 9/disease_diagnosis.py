print("Welcome to Jeshi Hospital")

name = input("Enter patient name: ")
gender = input("Enter gender: ")
age = input("Enter age: ")
residence = input("Enter place of residence: ")

symptom1 = input("Enter Symptom 1: ").lower()
symptom2 = input("Enter Symptom 2: ").lower()

if (symptom1 == "fever" and symptom2 == "headache") or (symptom1 == "headache" and symptom2 == "fever"):
    diagnosis = "Malaria"
elif (symptom1 == "fever" and symptom2 == "fatigue") or (symptom1 == "fatigue" and symptom2 == "fever"):
    diagnosis = "Typhoid"
elif (symptom1 == "cough" and symptom2 == "fatigue") or (symptom1 == "fatigue" and symptom2 == "cough"):
    diagnosis = "Pneumonia"
elif (symptom1 == "thirst" and symptom2 == "fatigue") or (symptom1 == "fatigue" and symptom2 == "thirst"):
    diagnosis = "Diabetes"
else:
    diagnosis = "Unrecognized symptom combination. Please consult a doctor."

print("\n--- Patient Diagnosis Report ---")
print("Name:", name)
print("Gender:", gender)
print("Age:", age)
print("Residence:", residence)
print("Symptoms Entered:", symptom1, "and", symptom2)
print("Diagnosis:", diagnosis)
