# Task 9: Disease Diagnosis Program

The complete runnable program is [disease_diagnosis.py](./disease_diagnosis.py). The sections below show the answers to each part in order.

## a. Display welcome message (2 marks)

```python
print("Welcome to Jeshi Hospital")
```

## b. Capture patient details (3 marks)

```python
name = input("Enter patient name: ")
gender = input("Enter gender: ")
age = input("Enter age: ")
residence = input("Enter place of residence: ")
```

## c. Capture two symptoms (3 marks)

```python
symptom1 = input("Enter Symptom 1: ").lower()
symptom2 = input("Enter Symptom 2: ").lower()
```

## d. Match symptom pairs to a diagnosis (6 marks)

```python
if (symptom1 == "fever" and symptom2 == "headache") or (symptom1 == "headache" and symptom2 == "fever"):
    diagnosis = "Malaria"
elif (symptom1 == "fever" and symptom2 == "fatigue") or (symptom1 == "fatigue" and symptom2 == "fever"):
    diagnosis = "Typhoid"
elif (symptom1 == "cough" and symptom2 == "fatigue") or (symptom1 == "fatigue" and symptom2 == "cough"):
    diagnosis = "Pneumonia"
elif (symptom1 == "thirst" and symptom2 == "fatigue") or (symptom1 == "fatigue" and symptom2 == "thirst"):
    diagnosis = "Diabetes"
```

## e. Handle unrecognized symptom combinations (3 marks)

This `else` block connects to the conditions in part d.

```python
else:
    diagnosis = "Unrecognized symptom combination. Please consult a doctor."
```

## f. Display the patient diagnosis report (3 marks)

```python
print("\n--- Patient Diagnosis Report ---")
print("Name:", name)
print("Gender:", gender)
print("Age:", age)
print("Residence:", residence)
print("Symptoms Entered:", symptom1, "and", symptom2)
print("Diagnosis:", diagnosis)
```

Run the complete program from this folder:

```sh
python3 disease_diagnosis.py
```
