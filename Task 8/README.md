# Task 8: Net-Salary Calculator

The complete runnable program is [net_salary_calculator.py](./net_salary_calculator.py). The sections below show the answers to each part in order.

## a. Capture employee details (5 marks)

```python
payroll_number = input("Enter Payroll Number: ")
name = input("Enter Name: ")
gender = input("Enter Gender: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary: "))
```

## b. Calculate gross pay (5 marks)

```python
house_allowance = 6500
medical_allowance = 5500
gross_pay = basic_salary + house_allowance + medical_allowance
```

## c. Calculate PAYE based on gross pay bracket (5 marks)

```python
if gross_pay <= 24000:
    paye = 0
elif gross_pay <= 32333:
    paye = gross_pay * 0.04
elif gross_pay <= 50000:
    paye = gross_pay * 0.05
else:
    paye = gross_pay * 0.06
```

## d. Calculate NHIF and NSSF (5 marks)

```python
nhif = gross_pay * 0.02
nssf = basic_salary * 0.03
```

## e. Compute total deductions and net pay (5 marks)

```python
total_deductions = paye + nhif + nssf
net_pay = gross_pay - total_deductions
```

## f. Display employee details and salary breakdown (5 marks)

```python
print("\n--- Employee Salary Breakdown ---")
print("Payroll Number:", payroll_number)
print("Name:", name)
print("Gender:", gender)
print("Department:", department)
print("Basic Salary: Ksh", basic_salary)
print("House Allowance: Ksh", house_allowance)
print("Medical Allowance: Ksh", medical_allowance)
print("Gross Pay: Ksh", gross_pay)
print("PAYE: Ksh", paye)
print("NHIF: Ksh", nhif)
print("NSSF: Ksh", nssf)
print("Total Deductions: Ksh", total_deductions)
print("Net Pay: Ksh", net_pay)
```

Run the complete program from this folder:

```sh
python3 net_salary_calculator.py
```
