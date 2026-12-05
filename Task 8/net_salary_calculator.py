payroll_number = input("Enter Payroll Number: ")
name = input("Enter Name: ")
gender = input("Enter Gender: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary: "))

house_allowance = 6500
medical_allowance = 5500
gross_pay = basic_salary + house_allowance + medical_allowance

if gross_pay <= 24000:
    paye = 0
elif gross_pay <= 32333:
    paye = gross_pay * 0.04
elif gross_pay <= 50000:
    paye = gross_pay * 0.05
else:
    paye = gross_pay * 0.06

nhif = gross_pay * 0.02
nssf = basic_salary * 0.03

total_deductions = paye + nhif + nssf
net_pay = gross_pay - total_deductions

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
